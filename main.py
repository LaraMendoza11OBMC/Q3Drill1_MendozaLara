from pyscript import document

def calculate_average(event):
    val1 = document.querySelector("#score1").value
    val2 = document.querySelector("#score2").value

    if val1 and val2:
        s1 = float(val1)
        s2 = float(val2)

        average = (s1 + s2) / 2

        if average >= 100:
            status = "Yes (Good Job!!!)"
        elif average >= 75:
            status = "Yes (Passed)"
        else:
            status = "No (Failed:())"

        document.querySelector("#avg-output").innerText = f"{average:.1f}"
        document.querySelector("#pass-output").innerText = status
    else:
        document.querySelector("#pass-output").innerText = "Please enter scores"