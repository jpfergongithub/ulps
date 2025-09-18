use "nlrb_representation_1961_1998.dta", clear
keep nlrb_id region r_type sic unit filed_date fst_union pet_union ///
	election_date won state closed_date city_name county_name
generate int sicnum = sic
order sicnum, after(sic)
export delimited using "representation_cases.csv", delimiter(",") ///
	replace
