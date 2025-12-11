from pyscript import display, document

def general_weighted_average(e):
    first_name = document.getElementById("first_name").value
    last_name = document.getElementById("last_name").value
    Science = float(document.getElementById("Science").value)
    Math = float(document.getElementById("Math").value)
    English = float(document.getElementById("English").value)
    Filipino = float(document.getElementById("Filipino").value)
    Pe = float(document.getElementById("PE").value)
    Ict = float(document.getElementById("Computer").value)

subjects = ("Science," "Math," "English," "Filipino," "Pe," "Ict")

summary = f"""{"Subjects"[0]}: {"Science": .0f}
{"Subjects"[1]}: {"Math": .0f}
{"Subjects"[2]}: {"English": .0f}
{"Subjects"[3]}: {"Filipino": .0f}
{"Subjects"[4]}: {"Pe": .0f}
{"Subjects"[5]}: {"Ict": .0f}
"""
gwa = summary

display(f'name: {"first_name"} {"last_name"}', Target="student info")
display(summary, Target="summary")
display(f'General Weighted Average is {gwa: .2f}', Target="output")

