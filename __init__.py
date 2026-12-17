# coding: utf-8
"""
Base para desarrollo de modulos externos.
Para obtener el modulo/Funcion que se esta llamando:
     GetParams("module")

Para obtener las variables enviadas desde formulario/comando Rocketbot:
    var = GetParams(variable)
    Las "variable" se define en forms del archivo package.json

Para modificar la variable de Rocketbot:
    SetVar(Variable_Rocketbot, "dato")

Para obtener una variable de Rocketbot:
    var = GetVar(Variable_Rocketbot)

Para obtener la Opcion seleccionada:
    opcion = GetParams("option")


Para instalar librerias se debe ingresar por terminal a la carpeta "libs"

    pip install <package> -t .

"""

import os
import sys
import traceback
import requests

# Add the libs folder to the system path
base_path = tmp_global_obj["basepath"] #type:ignore
fintoc_directory_path = os.path.join(base_path, "modules", "Fintoc")
fintoc_libs_path = os.path.join(fintoc_directory_path, "libs") 

if fintoc_libs_path not in sys.path:
    sys.path.append(fintoc_libs_path)

global fintoc_mod

DEFAULT_CONNECT_TIMEOUT = 30  # segundos para establecer la conexión
DEFAULT_READ_TIMEOUT = 60     # segundos para esperar la respuesta


def request(method, url, timeout, **kwargs):
    try:
        return requests.request(method, url, timeout=timeout, **kwargs)
    except requests.exceptions.ConnectTimeout:
        raise Exception(f"Could not connect to Fintoc within {timeout[0]:g} seconds.")
    except requests.exceptions.ReadTimeout:
        raise Exception(f"Fintoc did not respond within {timeout[1]:g} seconds.")
    except requests.exceptions.ConnectionError as e:
        raise Exception(f"Connection error with Fintoc: {e}")
    
class Fintoc:

    def __init__(self, api_key,timeout=None):
        
        self.api_key = api_key
        
        if timeout not in (None, ""):
            try:
                timeout = float(timeout)
            except ValueError:
                raise Exception("El timeout debe ser un número de segundos")
            if timeout <= 0:
                raise Exception("El timeout debe ser mayor que 0")
        
        self.timeout=(timeout if timeout not in (None, "") else DEFAULT_CONNECT_TIMEOUT, DEFAULT_READ_TIMEOUT)
        self.getCert()


    def getCert(self):
        self.base_url = "https://api.fintoc.com/v1/links/"
        self.headers = {
            'accept': 'application/json',
            'Authorization': '{}'.format(self.api_key)
        }

        r = request("get", self.base_url, timeout=self.timeout, headers=self.headers)

        if r.status_code == 200:
            return True
        if r.status_code == 401:
            raise Exception("Invalid API Key")


    def listLinks(self, only_id, status=None):
        url = "https://api.fintoc.com/v1/links/"

        if status:
            url += f"?status={status}"

        r = requests.get(url, headers=self.headers, timeout=self.timeout)

        if only_id:
            return [link["id"] for link in r.json()]
        else:
            return r.json()


    def retrieveLink(self, link_token):
        url = f"https://api.fintoc.com/v1/links/{link_token}"
        r = requests.get(url, headers=self.headers, timeout=self.timeout)
        return r.json()


    def listInvoices(self, link_token):
        url = f"https://api.fintoc.com/v1/invoices?link_token={link_token}"
        r = requests.get(url, headers=self.headers, timeout=self.timeout)
        return r.json()


    def listAccounts(self, only_id, link_token):
        url = f"https://api.fintoc.com/v1/accounts?link_token={link_token}"
        r = requests.get(url, headers=self.headers, timeout=self.timeout)

        if only_id:
            return [link["id"] for link in r.json()]
        else:
            return r.json()


    def retrieveAccount(self, account_id, link_token):
        url = f"https://api.fintoc.com/v1/accounts/{account_id}?link_token={link_token}"
        r = requests.get(url, headers=self.headers, timeout=self.timeout)
        return r.json()


    def listMovements(self, account_id, link_token, only_id):
        url = f"https://api.fintoc.com/v1/accounts/{account_id}/movements?link_token={link_token}"
        r = requests.get(url, headers=self.headers, timeout= self.timeout)

        if only_id:
            return [link["id"] for link in r.json()]
        else:
            return r.json()


    def retrieveMovement(self, movement_id, account_id, link_token):
        url = f"https://api.fintoc.com/v1/accounts/{account_id}/movements/{movement_id}?link_token={link_token}"
        r = requests.get(url, headers=self.headers, timeout=self.timeout)
        return r.json()



module = GetParams("module")

try:
    if module == "config":
        try:
            api_key = GetParams("secret_key")
            result = GetParams("result")
            timeout = GetParams("timeout")

            fintoc_mod = Fintoc(api_key, timeout)

            SetVar(result, True)

        except Exception as e:
            SetVar(result, False)
            PrintException()
            raise e


    if module == "listLinks":
        status = GetParams("status")
        result = GetParams("result")
        only_id = GetParams("only_id")

        if only_id:
            only_id = True if only_id == "True" else False

        SetVar(result, fintoc_mod.listLinks(only_id, status))

    if module == "retrieveLink":
        link_token = GetParams("link_token")
        result = GetParams("result")

        SetVar(result, fintoc_mod.retrieveLink(link_token))

    if module == "listInvoices":
        link_token = GetParams("link_token")
        result = GetParams("result")

        SetVar(result, fintoc_mod.listInvoices(link_token))

    if module == "listAccounts":
        link_token = GetParams("link_token")
        result = GetParams("result")
        only_id = GetParams("only_id")
        
        if only_id:
            only_id = True if only_id == "True" else False

        SetVar(result, fintoc_mod.listAccounts(only_id, link_token))

    if module == "retrieveAccount":
        account_id = GetParams("account_id")
        link_token = GetParams("link_token")
        result = GetParams("result")

        SetVar(result, fintoc_mod.retrieveAccount(account_id, link_token))

    if module == "listMovements":
        account_id = GetParams("account_id")
        link_token = GetParams("link_token")
        only_id = GetParams("only_id")
        result = GetParams("result")

        if only_id:
            only_id = True if only_id == "True" else False

        SetVar(result, fintoc_mod.listMovements(account_id, link_token, only_id))

    if module == "retrieveMovement":
        movement_id = GetParams("movement_id")
        account_id = GetParams("account_id")
        link_token = GetParams("link_token")
        result = GetParams("result")

        SetVar(result, fintoc_mod.retrieveMovement(movement_id, account_id, link_token))

except Exception as e:
    traceback.print_exc()
    PrintException()
    raise e
