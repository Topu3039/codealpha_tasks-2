def log_alert(message):
    with open("alerts.log", "a") as file:
        file.write(message + "\n")