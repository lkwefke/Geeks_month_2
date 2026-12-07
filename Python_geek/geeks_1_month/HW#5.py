data = ("O!", "Megacom", "0705", "Beeline", "0550", "0770", "Katel", "0510", "Fonex", "0543")
designations = []
codes = []

for i in data:
    if i.isdigit():
        codes.append(i)
    else:
        designations.append(i)

operators = {name: {i} for name, i in zip(designations, codes)}

del operators["Katel"]
del operators["Fonex"]

operators["O!"].update(["0700", "0500"])
operators["Megacom"].update(["0555", "0999"])
operators["Beeline"].update(["0777", "0222"])

for operator, op_codes in operators.items():
  print(f"{operator} - {op_codes}")

