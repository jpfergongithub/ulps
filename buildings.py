import pandas as pd
import os.path
import numpy as np
import ast
import sqlite3 as sql
import datetime


def Destring(series):
    return series.replace('', np.nan).astype(float).astype('Int64')


def Encode(series, cleanup):
    return series.replace(cleanup).replace(
        '', np.nan).astype(float).astype('Int64')


def ReadDict(txt_dict):
    with open(txt_dict, 'r') as f:
        return ast.literal_eval(f.read())


def KeepNums(series):
    return pd.Series(np.where(series.str.isdigit(), series, ''))


def CreateConnection(db_file):
    conn = None
    try:
        conn = sql.connect(db_file)
        return conn
    except sql.Error as e:
        print(e)
    return conn


def CreateTable(conn, create_table_sql):
    try:
        c = conn.cursor()
        c.execute(create_table_sql)
    except sql.Error as e:
        print(e)


def FindScratches(indict, inunique, outfile):
    with open(outfile, 'a') as f:
        for item in inunique:
            if item in indict:
                continue
            else:
                f.write(str(item) + '\n')


def FindCandidateScratches(indict, inunique):
    scratchDict = {}
    for item in inunique:
        if item in indict:
            continue
        else:
            scratchDict[item] = ''
    return scratchDict


def IsDate(string):
    if len(string) != 6:
        return False
    else:
        try:
            datetime.datetime.strptime(string, '%y%m%d')
            return True
        except ValueError:
            return False


####################################################
# Variable value label definitions
####################################################
region_map = {1: 'Boston', 2: 'New York', 3: 'Buffalo', 4: 'Philadelphia',
              5: 'Baltimore', 6: 'Pittsburgh', 7: 'Detroit',
              8: 'Cleveland', 9: 'Cincinnati', 10: 'Atlanta',
              11: 'Winston Salem', 12: 'Tampa', 13: 'Chicago',
              14: 'St. Louis', 15: 'New Orleans', 16: 'Fort Worth',
              17: 'Kansas City', 18: 'Minneapolis', 19: 'Seattle',
              20: 'San Francisco', 21: 'Los Angeles', 22: 'Newark',
              23: 'Houston', 24: 'Santruce, PR', 25: 'Indianapolis',
              26: 'Memphis', 27: 'Denver', 28: 'Albuquerque',
              29: 'Brooklyn', 30: 'Milwaukee', 36: 'Portland, OR',
              37: 'Honolulu', 38: 'Peoria', 39: 'Hartford', 0: 'Null'}
state_map = {1: 'AL', 50: 'AK',  2: 'AZ', 3: 'AR', 4: 'CA', 5: 'CO',
             6: 'CT', 7: 'DE', 8: 'DC', 9: 'FL', 10: 'GA', 51: 'HI',
             11: 'ID', 12: 'IL', 13: 'IN', 14: 'IA', 15: 'KS', 16: 'KY',
             17: 'LA', 18: 'ME', 19: 'MD', 20: 'MA', 21: 'MI', 22: 'MN',
             23: 'MS', 24: 'MO', 25: 'MT', 26: 'NE', 27: 'NV', 28: 'NH',
             29: 'NJ', 30: 'NM', 31: 'NY', 32: 'NC', 33: 'ND', 34: 'OH',
             35: 'OK', 36: 'OR', 37: 'PA', 38: 'RI', 39: 'SC', 40: 'SD',
             41: 'TN', 42: 'TX', 43: 'UT', 44: 'VT', 45: 'VA', 46: 'WA',
             47: 'WV', 48: 'WI', 49: 'WY', 0: 'Null'}
county_map = ReadDict('val_maps/county_map.txt')
caseType_map = {1: 'CA', 2: 'CB', 3: 'CC', 4: 'CD', 8: 'CE', 9: 'CP',
                10: 'CG'}
sic57_map = ReadDict('val_maps/industry57_map.txt')
sic72_map = ReadDict('val_maps/industry72_map.txt')
sic87_map = ReadDict('val_maps/industry87_map.txt')
union_map = ReadDict('val_maps/union_map.txt')
union_long_map = ReadDict('val_maps/union_long_map.txt')
union_short_map = ReadDict('val_maps/union_short_map.txt')
refusalType_map = {1: 'Refusal on entire charge',
                   2: 'Refusal on part of charge',
                   3: 'Unilateral settlement agreement and refusal on all allegations or part of the allegations'}
roDispose_map = {0: 'Date RO Disp',
                 1: 'Date Settlement Agreement',
                 2: 'Date Withdrawn',
                 3: 'Date Hearing Closed',
                 4: 'Dated Motion for Summary Judgment',
                 5: 'Date for Stipulated Received',
                 6: 'Date Hearing Opened',
                 7: 'Date of Motion to Transfer'}
disposeMethod_map = {0: 'Dismissal letter issued',
                     1: 'R.D. approved withdrawal request',
                     2: 'Written S.A., Non-Bd. or oral agreement',
                     4: 'Complaint and notice of hearing issued'}
dateClosedType_map = {0: 'Date Closed',
                      1: 'Date Withdrawn',
                      2: 'Date Dismissed',
                      3: 'Date Closed Case Report',
                      4: 'Date Closed Automatic Decision',
                      5: 'Date Order Granting Withdrawal',
                      6: 'Date Order Granting Dismissal',
                      7: 'Date Circuit Court Appeals Upheld Dismissal',
                      8: 'Date Quashing 10K',
                      9: 'Date Transferred to another Region'}
stageClose_map = {0: 'Before Issuance of Complaint',
                  1: 'After Issuance of Complaint',
                  2: 'After Hearing Closed',
                  3: 'After Issuance of Adm. Judges Decision',
                  4: 'After Bd. Order Adopting Adm. Judges Decision in Absence of Exceptions',
                  5: 'After Stipulated Decision',
                  6: 'After Contested Board Decision',
                  7: 'After Consent Decree',
                  8: 'After C.A. Decree',
                  9: 'After Supreme Ct. Order or Cert Denied',
                  10: 'After Summary Decree',
                  11: 'After Summary Decree'}
closeMethod_map = {0: 'Dismissed',
                   1: 'Withdrawn',
                   2: 'Settled - Written S.A.',
                   3: 'Settled - Non Bd.',
                   10: 'Settled - Oral',
                   4: 'Full Compliance',
                   5: 'Partial Compliance',
                   6: 'Non-Compliance',
                   8: 'Otherwise',
                   9: 'Transferred to Another Region'}
bargainingStatus_map = {1: 'In Progress',
                        2: 'Initial Contract Signed',
                        3: 'Succeeding Contract Signed',
                        4: 'Abandoned - Plant Closed, Moved, or Sold',
                        5: 'Abandoned - Union No Longer Interested',
                        9: 'Abandoned - Other'}

####################################################
# Read in data files from raw sources
####################################################
outfile = os.path.relpath('../data/ulps.db')
# Pre-CHIPS data comes in two files that need concatenating
infile_6376 = os.path.relpath('../canonical/pre-CHIPS/unf.labprac.c6376')
infile_7686 = os.path.relpath('../canonical/pre-CHIPS/unf.labprac.c7686')
columns_old = ['region', 'caseType', 'caseNumber', 'dateFiled',
               'county', 'state', 'industry', 'complainant',
               'respondent', 'numberEmployed', 'allegations',
               'other8bAllegations', 'number8a3Or8b2',
               'situationControl', 'numberCharges', 'chargeType',
               'xControl', 'numberAllegations', 'lastActionDate',
               'status', 'formalActionControl', 'machineControl',
               'machineControl2', 'factOfAdvice', 'refusalType',
               'factOfAppeal', 'roDispositionDate',
               'disposeMethod', 'filingDispositionLag', 'blank',
               'collyerDeferral', 'dateClosed', 'filingClosedLag',
               'stageClose', 'closeMethod', 'reasonOrRemedy',
               'bargainingStatus', 'solicitationInvestigationStage',
               'witnessContact', 'final']
widths_old = [2, 1, 7, 3, 3, 2, 3, 4, 4, 4, 2, 2, 2, 1, 3, 1, 1, 2, 4, 2,
              1, 1, 1, 1, 1, 1, 3, 1, 2, 1, 1, 3, 2, 1, 1, 2, 1, 1, 1, 1]
ulp_6376 = pd.read_fwf(infile_6376, header=None, names=columns_old,
                       widths=widths_old)
ulp_7686 = pd.read_fwf(infile_7686, header=None, names=columns_old,
                       widths=widths_old)
ulp1 = ulp_6376.append(ulp_7686)
ulp1 = ulp1.reset_index()
ulp1 = ulp1.drop(['blank', 'solicitationInvestigationStage',
                  'witnessContact', 'final', 'xControl',
                  'other8bAllegations'], axis=1)
# CHIPS data
infile_8499 = os.path.relpath('../data/ulp8499-C.txt')
columns_new = ['category', 'region', 'caseType', 'caseNumber',
               'Suffix', 'SetId', 'segmentDate', 'sequence',
               'filler', 'lastActionDate', 'dateFiled', 'county',
               'state', 'industry', 'complainant',
               'jointComplainant', 'respondent', 'jointRespondent',
               'numberEmployed', 'allegations',
               'number8a3Or8b2', 'situationControl', 'numberCharges',
               'chargeType', 'numberAllegations', 'status',
               'formalActionControl', 'machineControl',
               'proceedingControl', 'factOfAdvice', 'refusalType',
               'factOfAppeal', 'roDisposition',
               'roDispositionDate', 'disposeMethod',
               'collyerDeferral', 'dateCollyerBegan',
               'dateCollyerEnd', 'dateClosedType', 'dateClosed',
               'stageClose', 'closeMethod', 'reasonOrRemedy',
               'bargainingStatus', 'deleteStatus']
widths_new = [1, 2, 2, 5, 3, 2, 6, 1, 2, 6, 6, 3, 2, 3, 4, 1, 4, 1,
              5, 2, 4, 1, 3, 1, 2, 2, 1, 1, 1, 1, 1, 1, 1, 6, 1, 1,
              6, 6, 1, 6, 1, 1, 2, 1, 1]
ulp2 = pd.read_fwf(infile_8499, header=None, names=columns_new,
                   widths=widths_new, index_col=False)
ulp2 = ulp2[ulp2.category == 'C']
ulp2 = ulp2.drop(['category', 'Suffix', 'SetId', 'segmentDate', 'sequence',
                  'filler', 'jointComplainant', 'jointRespondent',
                  'dateCollyerBegan', 'dateCollyerEnd', 'deleteStatus'],
                 axis=1)

####################################################
# Cleaning variables that DIFFER in the datasets
####################################################
# Date filed: In pre-CHIPS we assume that 'X' and 'R', shown as
# November and December in the codebook , are '-' and '&'.
ulp1['dateFiled'] = pd.to_datetime(('19' + ulp1['dateFiled'].str[1:3]
                                    + ulp1['dateFiled'].str[0].replace(
                                        {'0': '10', '-': '11', '&': '12'})
                                    + '01'), format='%Y%m%d',
                                   errors='coerce')
ulp2['dateFiled'] = pd.to_datetime('19' + ulp2['dateFiled'],
                                   format='%Y%m%d', errors='coerce')
# Industry shenanigans!
#
# There are 1957 and 1972 editions of the SIC. sicEdition flags the
# different sets. WITHIN the scratch and map files, we add a zero to
# the end of one- and two-digit codes. I.e., 1 -> 10 and 10 ->
# 100. The SIC is lexicographic and so should start with zero to avoid
# ambiguity, but numeric dictionary keys cannot have leading zeros.
scratch57 = ReadDict('val_maps/industry57_scratch.txt')
scratch72 = ReadDict('val_maps/industry72_scratch.txt')
ulp1['sicEdition'] = np.where(ulp1['dateFiled'].dt.year <= 1971, 1957, 1972)
ulp1.loc[ulp1['sicEdition'] == 1957, 'industry'] = \
    ulp1['industry'].replace(scratch57)
ulp1.loc[ulp1['sicEdition'] == 1972, 'industry'] = \
    ulp1['industry'].replace(scratch72)
ulp1['industry'] = Destring(ulp1['industry'])
# The CHIPS data has more code because, ironically, it has fewer
# errors. It makes sense to do the corrections in this file.
ulp2['sicEdition'] = np.where(ulp2['dateFiled'].dt.year <= 1986, 1972, 1987)
ulp2.loc[ulp2['sicEdition'] == 1972, 'industry'] = \
    ulp2['industry'].replace(sic72_map)
ulp2.loc[ulp2['sicEdition'] == 1987, 'industry'] = \
    ulp2['industry'].replace(sic87_map)
# Remove non-numeric industry entries
ulp2['industry'] = ulp2['industry'].replace({'39-': '399', '39': '399',
                                             '---': '', '73-': '', 'N': ''})
# Create a list with the values of industry that are present in the
# 1972 map. Then build a dictionary with values of industry that are
# NOT in the 1972 map.
foo = ulp2.loc[ulp2['sicEdition'] == 1972]['industry'].replace(
    '', np.nan).astype(float).unique()
scratch72chips = FindCandidateScratches(sic72_map, foo)
# 39 should be 399, as per above.  We think 308 should be 380; 817;
# should be 807. SIC87 122 is the same as SIC72 121. All of the rest
# look like transposition typos.
scratch72chips_to_change = {39: 399, 116: 161, 216: 261, 416: 461,
                            617: 671, 217: 271, 312: 321, 308: 380, 817:
                            807, 117: 171, 112: 121, 812: 821, 449: 494,
                            122: 121, 738: 783}
for key, value in scratch72chips_to_change.items():
    scratch72chips[key] = value
ulp2.loc[ulp2['sicEdition'] == 1972, 'industry'] = \
    ulp2['industry'].replace(scratch72chips)
# Set values that are not in scratch72_map to null.
inds = ulp2.loc[ulp2['sicEdition'] == 1972]['industry'].unique()
for ind in inds:
    if ind == '':
        continue
    elif float(ind) in sic72_map.keys():
        continue
    else:
        ulp2.loc[ulp2['sicEdition'] == 1972, 'industry'] = \
            ulp2['industry'].replace(ind, '')
# Now we do the 1987 observations
foo = ulp2.loc[ulp2['sicEdition'] == 1987]['industry'].replace(
    '', np.nan).astype(float).unique()
scratch87 = FindCandidateScratches(sic87_map, foo)
# Most 1987 anomalies have to be moved to a miscellaneous category,
# one digit up. A few make sense as single-line transpositions.
scratch87_to_change = {444: 440, 334: 330, 148: 140, 307: 308, 121: 122,
                       381: 380, 264: 267, 446: 440, 234: 238, 621: 620,
                       224: 220, 471: 470}
for key, value in scratch87_to_change.items():
    scratch87[key] = value
ulp2.loc[ulp2['sicEdition'] == 1987, 'industry'] = \
    ulp2['industry'].replace(scratch87)
inds = ulp2.loc[ulp2['sicEdition'] == 1987]['industry'].unique()
for ind in inds:
    if ind == '':
        continue
    elif float(ind) in sic87_map.keys():
        continue
    else:
        ulp2.loc[ulp2['sicEdition'] == 1987, 'industry'] = \
            ulp2['industry'].replace(ind, '')
ulp2['industry'] = Destring(ulp2['industry'])
# Case type: Pre-CHIPS, the caseType value that doesn't match the
# codebook is '}'. We assume these are CG cases, which are in CHIPS.
caseType_scratch = {'X': '10', '0': '10', '}': '10'}
ulp1['caseType'] = Encode(ulp1['caseType'], caseType_scratch)
ulp2['caseType'] = ulp2['caseType'].replace({'CA': 1, 'CB': 2, 'CC':
                                             3, 'CD': 4, 'CE': 8, 'CP':
                                             9, 'CG': 10}).astype('Int64')
# Last action date: Pre-CHIPS, we break it into components and deal
# separately, then merge. It's easier in CHIPS because formatted
# right.
ulp1['layear'] = ulp1['lastActionDate'].str[3].replace('C', '')
ulp1['layear'] = ulp1['layear'].replace(
    '', np.nan).astype(float) + ((ulp1['dateFiled'].dt.year // 10) * 10)
ulp1['layear'] = np.where(ulp1['layear'] >= ulp1['dateFiled'].dt.year,
                          ulp1['layear'], ulp1['layear'] + 10)
ulp1['layear'] = ulp1['layear'].astype('Int64')
ulp1['lamonth'] = ulp1['lastActionDate'].str[0].replace(
    {'0': '10', '-': '11', '&': '12'})
ulp1['lamonth'] = Destring(KeepNums(ulp1['lamonth']))
ulp1['laday'] = ulp1['lastActionDate'].str[1:3]
ulp1['laday'] = KeepNums(ulp1['laday'])
ulp1['laday'] = ulp1['laday'].replace('', np.nan).astype(float)
ulp1['laday'] = np.where(ulp1['laday'] < 32, ulp1['laday'], np.nan)
ulp1['laday'] = np.where(ulp1['laday'] > 0, ulp1['laday'], np.nan)
ulp1['laday'] = ulp1['laday'].astype('Int64')
ulp1['lastActionDate'] = pd.to_datetime((
    ulp1.layear*10000+ulp1.lamonth*100+ulp1.laday).apply(str),
                                       format='%Y%m%d', errors='coerce')
ulp1 = ulp1.drop(['layear', 'lamonth', 'laday'], axis=1)
ulp2 = ulp2[ulp2['lastActionDate'].str.len() == 6]
ulp2['lastActionDate'] = pd.to_datetime(ulp2.lastActionDate)
# Regional office disposition date: Again, simpler in CHIPS
roDispositionDate_scratch = ReadDict(
    'val_maps/regionOfficeDisposition_scratch.txt')
ulp1['roDispositionDate'] = ulp1['roDispositionDate'].replace(
    roDispositionDate_scratch)
ulp1['roDispositionDate'] = pd.to_datetime((ulp1['roDispositionDate'].str[
    1:3] + ulp1['roDispositionDate'].str[0].replace(
        {'0': '10', '-': '11', '&': '12'}) + '01'), format='%y%m%d',
                                          errors='coerce')
ulp2['roDispositionDate'] = ulp2['roDispositionDate'].replace(np.nan, '0')
ulp2['roDispositionDate'] = pd.to_datetime(np.where(
    ulp2['roDispositionDate'].apply(IsDate) == False, '',
    ulp2['roDispositionDate']))
# Date closed
ulp1['dateClosed'] = ulp1['dateClosed'].replace('999', '')
ulp1['dateClosed'] = pd.to_datetime(
    ('19' + ulp1['dateClosed'].str[1:3] + ulp1['dateClosed'].str[0].replace({
        '0': '10', '-': '11', '&': '12'}) + '01'),
    format='%Y%m%d', errors='coerce')
ulp2['dateClosed'] = ulp2['dateClosed'].replace(np.nan, '0')
ulp2['dateClosed'] = pd.to_datetime(np.where(ulp2['dateClosed'].apply(
    IsDate) == False, '', ulp2['dateClosed']))
# The CHIPS data has how the case was closed, as well
ulp2['dateClosedType'] = ulp2['dateClosedType'].astype('Int64')
# The filing-disposition lag is just a number, in principle. Notice
# though that days are coded in tens. So actually this goes up to
# 1,000 days. There is no counterpart for this in the CHIPS data
# because they record the actual date of the roDisposition.
ulp1['filingDispositionLag'] = Destring(KeepNums(
    ulp1['filingDispositionLag'])) * 10
# The filing-closed lag works like the filing-disposition lag.
ulp1['filingClosedLag'] = Destring(KeepNums(ulp1[
    'filingClosedLag'])) * 10
# County: We have to paste county into state before we get to that point
for df in [ulp1, ulp2]:
    df['county'] = df['state'].astype(str).str[:2].str.lstrip(
        '0').str.rstrip('.') + df['county']
    df['county'] = np.where(df['county'].str[:2] == 'na', '', df['county'])
county_scratch1 = ReadDict('val_maps/county_scratch1.txt')
ulp1['county'] = Encode(ulp1['county'], county_scratch1)
county_scratch2 = ReadDict('val_maps/county_scratch2.txt')
ulp2['county'] = Encode(ulp2['county'], county_scratch2)

####################################################
# Concatenate the dataframes
####################################################

ulp = ulp1.drop('index', axis=1).append(ulp2)
ulp = ulp.reset_index()
ulp = ulp.drop('index', axis=1).reset_index()

####################################################
# Cleaning remaining variables
####################################################

# NLRB region
region_scratch = {31: 21, 33: 38, 99: np.nan}
ulp['region'] = Encode(ulp['region'], region_scratch)
ulp['region'] = ulp['region'].fillna(0)
ulp['region'] = ulp['region'].map(region_map).astype('category')
ulp['region'] = ulp['region'].cat.remove_categories(['Null'])

# State
state_scratch = {'54': '', '5K': '', '&7': '', '&': '', '2Y': '', '87': '',
                 '0': '', '67': '', '81': '', '0D': '', '73': '', '55': '',
                 '74': '', '00': '', '97': '', '79': '', '70': '', '3': '',
                 '1': '', '4': '', '53': '', '72': '', '91': '', '71': '',
                 '61': '', '99': '', '52': '', '87': '', '94': '', '90': '',
                 '60': '', '80': '', '6S': '', '7R': '', '1R': '', '1S': '',
                 '7S': '', '4S': '', '59': '', '5R': '', '8S': '', '0R': '',
                 '8R': '', '0S': '', '2S': '', '3S': '', '5S': '', '9S': '',
                 '2': '02', '8': '08', '2R': '', '9R': '', '6R': '',
                 '81': '', '9C': '', '7C': '', '4R': '', '5': '05', '3R': '',
                 '3C': '', '5C': '', '9': '09', '4C': '', '92': '',
                 '61': '', '\\2': '', '*9': '', '52': '', '54': '', '87': '',
                 '91': ''}
ulp['state'] = Encode(ulp['state'], state_scratch)
ulp['state'] = ulp['state'].fillna(0)
ulp['state'] = ulp['state'].map(state_map).astype('category')
ulp['state'] = ulp['state'].cat.remove_categories(['Null'])

# Complainant: We presume the first character (zone) in complainant
# does us no good.
ulp['complainant'] = np.where(ulp['complainant'].str[1:4].str.isdigit(),
                              ulp['complainant'].str[1:4], '')
complainant_replace = "'000', '1000'"
ulp['complainant'] = Encode(ulp['complainant'], complainant_replace)

# Respondent: Appears to be a mess and we don't have a clear way to
# clean it up. We're just going to keep it as a string for now.

# Number Employed: We think that 'J' at the start of these probably is
# a typo for '4'. Everywhere else, we set typos to missing.
ulp['numberEmployed'] = ulp['numberEmployed'].replace('^J([0-9]+)', '4\\1',
                                                      regex=True)
# Then several variables just need destringing.
for column in ['numberEmployed', 'allegations', 'number8a3Or8b2',
               'situationControl', 'numberCharges', 'numberAllegations']:
    ulp[column] = Destring(KeepNums(ulp[column]))

# I am unclear about Status, so I'll keep it as a string. Ditto for
# several of the machine controls, formal action controls etc.

# Fact of advice and fact of appeal are flags
for column in ['factOfAdvice', 'factOfAppeal']:
    ulp[column] = Destring(pd.Series(np.where(ulp[column] == '1', '1', '')))

# Refusal type
refusalType_scratch = {'0': '', '9': '', '6': '', '4': '', '7': '', '5': '',
                       '8': '', '-': '', 'B': '', 'D': '', 'A': '', 'E': '',
                       'M': '', 'N': '', 'K': ''}
ulp['refusalType'] = Encode(ulp['refusalType'], refusalType_scratch)

# Disposition method
disposeMethod_scratch = {'5': '', '3': '', 'S': '', 'U': '', '9': '',
                         '6': '', '8': '', '7': '', '/': '', 'L': '',
                         '-': '', 'C': '', 'V': '', 'A': '', 'B': ''}
ulp['disposeMethod'] = Encode(ulp['disposeMethod'], disposeMethod_scratch)

# Collyer deferral
ulp['collyerDeferral'] = Destring(pd.Series(np.where(
    (ulp1['collyerDeferral'].notnull()) & (ulp['collyerDeferral'] != '0'),
    '1', '')))

# Closing stage and method
stageClose_scratch = {'A': '', '{': '', '}': '', 'F': '', 'Q': '', 'L': '',
                      'R': 10, '&': 11}
ulp['stageClose'] = Encode(ulp['stageClose'], stageClose_scratch)
closeMethod_scratch = {'L': 10, '7': '', '}': '', 'K': '', '{': '', 'J': '',
                       'C': '', '-': ''}
ulp['closeMethod'] = Encode(ulp['closeMethod'], closeMethod_scratch)

# We keep reasonOrRemedy as an object in both datasets, because it
# looks screwy. For example, only three of the ten top values
# are listed as allowed in the codebook.
# remedy = {'01': 'Past Notice',
#           '02': 'Withdrawn Assistance from Union',
#           '04': 'Disestablish Union',
#           '08': 'End Picketing',
#           '16': 'Bargain',
#           '32': 'End Work Stoppage',
#           '97': 'Other Conditions of Employment Improved',
#           '99': 'Other Remedies'}

# Bargaining status at closure
bargainingStatus_scratch = {'7': '', '0': '', '6': '', '8': '', 'C': '',
                            '-': '', '\x7f': ''}
ulp['bargainingStatus'] = Encode(ulp['bargainingStatus'],
                                 bargainingStatus_scratch)

# Write to the simplest of SQLite3 databases
conn = CreateConnection(outfile)
c = conn.cursor()

sql_create_ulp_table = '''CREATE TABLE IF NOT EXISTS ulp (
_id INTEGER PRIMARY KEY,
caseNumber TEXT,
region INTEGER,
caseType INTEGER,
dateFiled TIMESTAMP,
county INTEGER,
state INTEGER,
industry INTEGER,
complainant INTEGER,
respondent TEXT,
numberEmployed INTEGER,
lastActionDate TIMESTAMP,
dateClosed TIMESTAMP,
dateClosedType INTEGER,
stageClose INTEGER,
closeMethod INTEGER,
sicEdition INTEGER
);'''
CreateTable(conn, sql_create_ulp_table)
ulp[['caseNumber', 'region', 'caseType', 'dateFiled', 'county',
     'state', 'industry', 'complainant', 'respondent',
     'numberEmployed', 'lastActionDate', 'dateClosed',
     'dateClosedType', 'stageClose', 'closeMethod',
     'sicEdition']].to_sql('ulp', conn, if_exists='append',
                           index_label='_id')

sql_create_ulp_rare_table = '''CREATE TABLE IF NOT EXISTS ulp_rare (
_id INTEGER PRIMARY KEY,
allegations INTEGER,
number8a3Or8b2 INTEGER,
situationControl INTEGER,
numberCharges INTEGER,
chargeType TEXT,
numberAllegations INTEGER,
status TEXT,
formalActionControl TEXT,
machineControl TEXT,
machineControl2 TEXT,
proceedingControl TEXT,
factOfAdvice INTEGER,
refusalType INTEGER,
factOfAppeal INTEGER,
roDispositionDate TIMESTAMP,
roDisposition INTEGER,
disposeMethod INTEGER,
filingDispositionLag INTEGER,
collyerDeferral INTEGER,
filingClosedLag INTEGER,
reasonOrRemedy TEXT,
bargainingStatus INTEGER
);'''
CreateTable(conn, sql_create_ulp_rare_table)
ulp[['allegations', 'number8a3Or8b2', 'situationControl', 'numberCharges',
     'chargeType', 'numberAllegations', 'status', 'formalActionControl',
     'machineControl', 'machineControl2', 'proceedingControl',
     'factOfAdvice', 'refusalType',
     'factOfAppeal', 'roDispositionDate', 'roDisposition', 'disposeMethod',
     'filingDispositionLag', 'collyerDeferral', 'filingClosedLag',
     'reasonOrRemedy', 'bargainingStatus']].to_sql(
         'ulp_rare', conn, if_exists='append', index_label='_id')

# All of these are the variable value labels
table_maps = {'region': region_map, 'state': state_map, 'county': county_map,
              'sic57': sic57_map, 'sic72': sic72_map, 'sic87': sic87_map,
              'union_long': union_long_map, 'union_short': union_short_map,
              'refusalType': refusalType_map,
              'disposeMethod': disposeMethod_map,
              'stageClose': stageClose_map, 'closeMethod': closeMethod_map,
              'bargainingStatus': bargainingStatus_map}
for key in table_maps:
    sql_create_table = '''CREATE TABLE IF NOT EXISTS %s (
    %s_id INTEGER PRIMARY KEY,
    %s TEXT
    );''' % (key, key, key)
    CreateTable(conn, sql_create_table)
    for k in table_maps[key]:
        sequel = '''INSERT INTO %s(%s_id, %s) VALUES(?,?)''' % (key,
                                                                key, key)
        c.execute(sequel, (k, table_maps[key][k]))
        conn.commit()

####################################################
# Adding in state population
####################################################

# This is in here so that we can create a better scale for ULPs.

st_pops = pd.DataFrame(columns=['statename', 'state', 'year', 'population'])
for stid in state_map.keys():
    if stid == 0:
        continue
    else:
        state = state_map[stid]
        infile = os.path.relpath('../canonical/state_pop/%sPOP.CSV' % state)
        df = pd.read_csv(infile, header=0)
        df['year'] = df['DATE'].str[0:4].astype(float).astype('Int64')
        popvar = '%sPOP' % state
        df['population'] = df[popvar] * 1000
        df['statename'] = state
        df['state'] = stid
        df = df.drop(['DATE', popvar], axis=1)
        st_pops = st_pops.append(df)
st_pops = st_pops.reset_index()

sql_create_statepop_table = '''CREATE TABLE IF NOT EXISTS statepop (
_id INTEGER PRIMARY KEY,
state INTEGER,
statename TEXT,
year INTEGER,
population REAL
);'''
CreateTable(conn, sql_create_statepop_table)
st_pops[['statename', 'state', 'year', 'population']].to_sql(
    'statepop', conn, if_exists='append', index_label='_id')

####################################################
# Adding in state union density
####################################################
df = pd.read_csv(os.path.relpath(
    '../canonical/state_density_unionstats.csv')).rename(
        columns={'stateid': 'state', 'mem': 'density'})

sql_create_density_table = '''CREATE TABLE IF NOT EXISTS stdensity (
_id INTEGER PRIMARY KEY,
state INTEGER,
year INTEGER,
statename TEXT,
density REAL
);'''
CreateTable(conn, sql_create_density_table)
df[['state', 'year', 'statename', 'density']].to_sql(
    'stdensity', conn, if_exists='append', index_label='_id')

####################################################
# Read in r-cases created from Stata script,
# pull_r_cases.do
####################################################
infile = os.path.relpath('../data/representation_cases.csv')
df = pd.read_csv(infile, header=0, index_col=0, na_values='.')
df = df.reset_index()

####################################################
# Variable cleaning. All of this is to maximize
# compatibility with the c-cases we've done
####################################################
df.region = df.region.replace({24: 23, 33: 38, 32: 21, 31: 21, 34: 39})
df['industry'] = df['sicnum']
df['industryName'] = df['sic']
df['won'] = df['won'].replace({'Won': 1, 'Lost': 0}).astype(float).astype(
    'Int64')
df['industry'] = df['industry'].astype('Int64')
df['petitioner'] = df[
    'fst_union'].replace({'AAA': 1, 'ABG': 0, 'ACA': 548, 'ACI': 0,
                          'ACTWU': 583, 'ACWA': 322, 'AEA': 9, 'AFGE': 86,
                          'AFGLA': 0, 'AFGM': 88, 'AFGW': 84, 'AFHW': 0,
                          'AFM': 151, 'AFSCME': 219, 'AFT': 232,
                          'AFTRA': 207, 'AGM': 154, 'AGVA': 247, 'AIW': 5,
                          'ALA': 0, 'ALD': 0, 'ALO': 822, 'ALPA': 2,
                          'ANA': 748, 'APWU': 179, 'ARA': 455, 'ATC': 7,
                          'ATU': 223, 'AUA': 612, 'AWOC': 304, 'AWU': 3,
                          'AWWU': 0, 'BAC': 20, 'BBAI': 0, 'BCTD': 0,
                          'BCTW': 11, 'BCW': 26, 'BFCSD': 313, 'BLE': 531,
                          'BLFE': 134, 'BMWE': 142, 'BPBD': 13, 'BRC': 201,
                          'BRS': 562, 'BSAC': 805, 'BSOIW': 21, 'BSW': 17,
                          'BU': 0, 'CDHW': 0, 'CIU': 37, 'CLA': 807,
                          'CLC': 0, 'CLGW': 32, 'CMIU': 33, 'COIU': 0,
                          'CTD': 907, 'CWA': 473, 'CWERC': 0, 'DALU': 0,
                          'DGA': 992, 'DIS50': 361, 'DWW': 53, 'EASA': 0,
                          'EFPEO': 0, 'FEW': 0, 'FITW': 0, 'FIU': 0,
                          'FLU': 0, 'FMEW': 0, 'FSWU': 0, 'GAIU': 16,
                          'GBBA': 82, 'GCIA': 16, 'GCIU': 87, 'GMP M': 181,
                          'GPPAW': 181, 'GUA': 948, 'GW': 0, 'GWU': 0,
                          'HAU': 106, 'HCMW': 102, 'HERE': 105, 'IAFF': 71,
                          'IAM': 141, 'IATSE': 236, 'IAW': 0, 'IBB': 16,
                          'IBEW': 61, 'IBFO': 72, 'IBPAW': 181, 'IBT': 233,
                          'ICWU': 38, 'IFPTE': 52, 'ILA': 130, 'ILGWU': 121,
                          'ILWU': 549, 'IMU': 727, 'ISEU': 220, 'ISST': 865,
                          'ITU': 238, 'IUC': 0, 'IUE': 342, 'IUEC': 62,
                          'IUMSW': 403, 'IUOE': 63, 'IW': 0, 'IWA': 486,
                          'IWFL': 0, 'IWIU': 109, 'JLEB': 0, 'JSA': 221,
                          'JTUA': 231, 'JWU': 111, 'LDC': 132, 'LGPN': 101,
                          'LIU': 103, 'LIUNA': 103, 'LOCAL': 0, 'LPIU': 175,
                          'LWU': 384, 'MCBW': 146, 'MEBA': 401, 'MEMDW': 147,
                          'MESA': 601, 'MMP': 144, 'MMSW': 544, 'MPBP': 148,
                          'MPEA': 915, 'MTD': 0, 'NABET': 665, 'NALC': 125,
                          'NBPIW': 756, 'NCDW': 0, 'NFIU': 0, 'NIUC': 0,
                          'NMD': 734, 'NMU': 404, 'NOITU': 0, 'NPW': 101,
                          'NUHHC': 0, 'OCAW': 422, 'OPCM': 177,
                          'OPEIU': 166, 'OW': 0, 'PAT': 171, 'PGCU': 233,
                          'PGOC': 436, 'PGW': 946, 'PML': 173, 'PMW': 149,
                          'PORH': 0, 'PPA': 0, 'PPDSE': 183, 'PSPMW': 185,
                          'PSSEU': 986, 'PSW': 0, 'PTC': 0, 'PWU': 925,
                          'RCIA': 36, 'RMA': 0, 'RPU': 205, 'RTD': 0,
                          'RWAW': 204, 'RWDSU': 451, 'SAG': 226, 'SAPW': 0,
                          'SCG': 774, 'SCP': 0, 'SDGA': 775, 'SDM': 217,
                          'SEIU': 23, 'SFAAW': 222, 'SFL': 0, 'SIU': 211,
                          'SMW': 213, 'SW': 0, 'TAWAF': 0, 'TCBT': 0,
                          'TCU': 0, 'TMTF': 143, 'TNG': 411, 'TWIU': 237,
                          'TWU': 472, 'TWUA': 471, 'UA': 178, 'UAW': 303,
                          'UBC': 20, 'UE': 541, 'UFCW': 241, 'UFWA': 355,
                          'UGCW': 362, 'UGT': 648, 'UGW': 81, 'UIU': 246,
                          'UIWOA': 977, 'UJH': 104, 'UMW': 406, 'UNITE': 583,
                          'UPIU': 187, 'UPP': 172, 'UPWA': 0, 'URW': 452,
                          'USW': 463, 'UTSE': 581, 'UTU': 563, 'UTW': 0,
                          'UTWA': 239, 'UWA': 481, 'UWNE': 806, 'WA': 944,
                          'WGA': 780, 'WGCL': 83, 'WPC': 0, 'WPPW': 993,
                          'WW': 0, 'WWML': 122}).astype(
                              float).astype('Int64')
df = df.drop(['sic', 'sicnum', 'fst_union', 'pet_union'], axis=1)
df = df.rename(columns={'city_name': 'city', 'county_name': 'county',
                        'r_type': 'rcaseType', 'filed_date': 'dateFiled',
                        'election_date': 'dateElection', 'unit': 'runit',
                        'closed_date': 'dateClosed'})
df['state'] = df[
    'state'].replace({'AL': 1, 'AK': 50, 'AZ': 2, 'AR': 3, 'CA': 4, 'CO': 5,
                      'CT': 6, 'DE': 7, 'DC': 8, 'FL': 9, 'GA': 10, 'HI': 51,
                      'ID': 11, 'IL': 12, 'IN': 13, 'IA': 14, 'KS': 15,
                      'KY': 16, 'LA': 17, 'ME': 18, 'MD': 19, 'MA': 20,
                      'MI': 21, 'MN': 22, 'MS': 23, 'MO': 24, 'MT': 25,
                      'NE': 26, 'NV': 27, 'NH': 28, 'NJ': 29, 'NM': 30,
                      'NY': 31, 'NC': 32, 'ND': 33, 'OH': 34, 'OK': 35,
                      'OR': 36, 'PA': 37, 'RI': 38, 'SC': 39, 'SD': 40,
                      'TN': 41, 'TX': 42, 'UT': 43, 'VT': 44, 'VA': 45,
                      'WA': 46, 'WV': 47, 'WI': 48, 'WY': 49}).astype(
                          float).astype('Int64')
runit_map = {1: 'Production', 2: 'Drivers', 3: 'Clerical', 4: 'Departmental',
             5: 'Professional', 6: 'Craft', 7: 'Guard', 9: 'Other'}
df['runit'] = df['runit'].replace({'Production': 1, 'Drivers': 2,
                                   'Clerical': 3, 'Departmental': 4,
                                   'Professional': 5, 'Craft': 6,
                                   'Guard': 7, 'Other': 9}).astype(
                                       float).astype('Int64')
datevars = ['dateFiled', 'dateElection', 'dateClosed']
for date in datevars:
    df[date] = pd.to_datetime(df[date], format='%d%b%Y', errors='coerce')
df['county'] = df['county'].replace('\(city\)', '(City)', regex=True)
df['county'] = df['county'].replace(
    {'AK Anchorage': 'AK Greater Anchorage Area',
     'AK Bristol Bay': 'AK Bristol Bay Division',
     'AK Fairbanks North Star': 'AK North Star Borough',
     'AK Juneau': 'AK Greater Juneau Borough',
     'AK Kenai Peninsula': 'AK Kenai Peninsula-NW',
     'AK Kodiak Island': 'AK Kodiak Island Borough',
     'AK Matanuska-Susitna': 'AK Matanuska-Susitna Borough',
     'AK Sitka': 'AK Greater Sitka Borough',
     'AK Ketchikan Gateway': 'AK Gateway Borough',
     'AK Nome (CA)': 'AK Nome Division',
     'AK Petersburg (CA)': 'AK Wrangell-Petersburg',
     'AK Prince of Wales-Hyder (CA)': 'AK Prince of Wales Division',
     'AK Southeast Fairbanks (CA)': 'AK Southeast Fairbanks',
     'AK Valdez-Cordova (CA)': 'AK Valdez-Chitina-Whittier',
     'AK Wrangell': 'AK Wrangell-Petersburg',
     'AK Yukon-Koyukuk (CA)': 'AK Yukon-Koyukuk Division',
     'AR St. Francis': 'AR St Francis',
     'AZ La Paz': 'AZ Yuma',
     'CO Broomfield': 'CO Denver',
     'FL DeSoto': 'FL De Soto',
     'FL Miami-Dade': 'FL Dade',
     'FL St. Johns': 'FL St Johns',
     'FL St. Lucie': 'FL St Lucie',
     'GA DeKalb': 'GA De Kalb',
     'GA Bartow': 'GA Barton',
     'GA Bleckley': 'GA Blechley',
     'GA Spalding': 'GA Spaulding',
     'ID Owyhee': 'ID Owyhbe',
     'IL DeKalb': 'IL De Kalb',
     'IL DuPage': 'IL Du Page',
     'IL Edgar': 'IL Edgard',
     'IL LaSalle': 'IL La Salle',
     'IL St. Clair': 'IL St Clair',
     'IN Bartholomew': 'IN Bartholemew',
     'IN DeKalb': 'IN De Kalb',
     'IN LaPorte': 'IN La Porte',
     'IN LaGrange': 'IN Lagrange',
     'IN St. Joseph': 'IN St Joseph',
     'KY Larue': 'KY LaRue',
     'LA La Salle': 'LA LaSalle',
     'MD Baltimore (City)': 'MD Baltimore City',
     'MO St. Francois': 'MO Ste. Francois',
     'MO Ste. Genevieve': 'MO St. Genevieve',
     'NM Cibola': 'NM Valencia',
     'NM Doña Ana': 'NM Dona Ana',
     'NV Carson City (City)': 'NV Ormsby',
     'AK Aleutians West (CA)': np.nan,
     'AK Aleutians East': np.nan,
     'AK Dillingham (CA)': np.nan,
     'AK North Slope': np.nan,
     'AK Denali': np.nan,
     'AK Haines': np.nan,
     'AK Northwest Arctic': np.nan,
     'AK Skagway': np.nan,
     'AK Yakutat': np.nan,
     'VA Manassas (City)': np.nan})
county_map_reversed = ReadDict('val_maps/county_map_reversed.txt')
df['county'] = df['county'].replace(county_map_reversed).astype(
    float).astype('Int64')

####################################################
# Write the r-case data to the ULP database
####################################################
sql_create_rcase_table = '''CREATE TABLE IF NOT EXISTS rcase (
_rid INTEGER PRIMARY KEY,
region INTEGER,
rcaseType TEXT,
runit INTEGER,
dateFiled TIMESTAMP,
dateElection TIMESTAMP,
won INTEGER,
state INTEGER,
dateClosed TIMESTAMP,
city TEXT,
county INTEGER,
industry INTEGER,
industryName TEXT,
petitioner INTEGER
);'''
CreateTable(conn, sql_create_rcase_table)
df[['region', 'rcaseType', 'runit', 'dateFiled', 'dateElection', 'won',
    'state', 'dateClosed', 'city', 'county', 'industry', 'industryName',
    'petitioner']].to_sql('rcase', conn, if_exists='append',
                          index_label='_rid')

sql_create_table = '''CREATE TABLE IF NOT EXISTS runit (
runit_id INTEGER PRIMARY KEY,
runit TEXT
);'''
CreateTable(conn, sql_create_table)
for k in runit_map:
    sequel = '''INSERT INTO runit(runit_id, runit) VALUES(?,?)'''
    c.execute(sequel, (k, runit_map[k]))
    conn.commit()
