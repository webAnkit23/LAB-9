generate_password = lambda s : "".join(word[0].upper() + str(len(word))for word in s.split())

apps = {}
password = {}
n = int(input("enter no of applications "))

for i in range(n):
    app = input("enter application\n")
    sentence = input("enter sentence for the application")
    apps[app] = sentence
    pwd = generate_password(sentence)
    password[app] = pwd

for app, sent in app.items() :
    print(f"{app} -> {sent}")

for app, pwd in password.items() :
    print(f'{app} -> {pwd}')