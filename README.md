# ulps
Data and code for building a record of unfair labor practice cases from 1963 to 1999.

Unfair labor practices are defined under section 8 of the National Labor Relations Act of 1935, as amended. Section 8(a) lists activities for which employers can be charged, such as 8(a)(1), "to interfere with, restrain, or coerce employees in the exercise of rights guaranteed in section 7"; or 8(a)(3), "by discrimination in regard to hire or tenure of employment or any term or condition of employment to encourage or discourage membership in any labor organization." Intimidation and firing, basically. Section 8(b) lists acts for which _unions_ can be charged. Such charges are filed with the National Labor Relations Board (NLRB).

The NLRB publishes tabular summaries of ULP charges in its annual reports, but these are of limited use to researchers. We want the micro-data: the records of charges themselves. Historically, these were scattered in several archives. I have assembled some of these and written scripts to build a single archive. That code lives here.

I have three files holding ULP charges. Two of them--unf.labprac.c6376 and unf.labprac.c7686--were part of an archive that was deposited at Cornell's Institute for Social and Economic Research in the 1980s. These files contain 80-character records that began their lives as punched cards, one card per charge. The third file, ulp8499-C.txt, was created by researchers at the AFL-CIO in the early 2000s and holds records from the NLRB's Case Handling and Information Processing System (CHIPS), active in those years. These records are a bit more verbose but still need some cleaning and encoding.

The python script build_db.py cleans, encodes, and assembles these various records. writes these to a sqLite3 database, ulps.db, a copy of which I host on my website. You could just download that; I keep this code here to be transparent about where the database came from.

This database holds three other pieces of information that can be useful for working with ULP charges, calculating their relative frequency and so on. First, I include state-level population (by year, taken from records in the state_pop sub-folder); statel-level union density, again by year, from Hirsch and Mcpherson's excellent Unionstats database; and 
