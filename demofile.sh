
mkdir templates 
python3 scaffold.py user username email phone country_id:references password fm
python3 scaffold.py country name
python3 scaffold.py programminglanguage name short_name
python3 scaffold.py programming_words word description programminglanguage_id:references
python3 scaffold.py framework name programminglanguage_id:references user_id:references
python3 scaffold.py build_step framework_id:references description
python3 scaffold.py hardware name description pic:file user_id:references
python3 scaffold.py waypoints user_id:references lat lon place_name
python3 scaffold.py emancipation ligne_de_code detournement_regles_etablies user_id:references
