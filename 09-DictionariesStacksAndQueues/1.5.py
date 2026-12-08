countries = [
	{"name": "Poland", "population": 38000000},
	{"name": "Germany", "population": 83200000},
	{"name": "France", "population": 68000000},
	{"name": "Italy", "population": 58900000},
	{"name": "Spain", "population": 48400000},
]

print("COUNTRY POPULATION")
for country in countries:
	print(f"{country['name']:<8} {country['population']}")
