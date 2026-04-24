import json

# Variable json_file requerida
with open('/home/devasc/labs/devnet-src/parsing/myfile.json', 'r') as json_file:
    # Variable ourjson requerida
    ourjson = json.load(json_file)

print("Token:", ourjson['access_token'])
print("Tiempo restante (segundos):", ourjson['expires_in'])
