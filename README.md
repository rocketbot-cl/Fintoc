



# Fintoc
  
Module to interact with Fintoc from Rocketbot through its REST API.  

*Read this in other languages: [English](README.md), [Português](README.pr.md), [Español](README.es.md)*

## How to install this module
  
To install the module in Rocketbot Studio, it can be done in two ways:
1. Manual: __Download__ the .zip file and unzip it in the modules folder. The folder name must be the same as the module and inside it must have the following files and folders: \__init__.py, package.json, docs, example and libs. If you have the application open, refresh your browser to be able to use the new module.
2. Automatic: When entering Rocketbot Studio on the right margin you will find the **Addons** section, select **Install Mods**, search for the desired module and press install.  


## Overview


1. Login Fintoc  
Connect with Fintoc using your Secret Key

2. List Links  
Lists all the Links you have created. The listed Links are returned in order, with the last Link created being the first.

3. Retrieve Link  
Get the details of a Link, including associated accounts and their balances.

4. List Invoices  
List all invoices

5. List Accounts  
List all accounts associated to a Link

6. Retrieve Account  
Retrieve an account by its ID.

7. List Movements  
Retrieve a list of movements from a given account.

8. Retrieve Movement  
Retrieve a movement by its ID and the ID of the account it belongs to.  




----
### OS

- windows
- mac
- linux
- docker

### Dependencies
- [**python-requests**](https://pypi.org/project/python-requests/)
### License
  
![MIT](https://camo.githubusercontent.com/107590fac8cbd65071396bb4d04040f76cde5bde/687474703a2f2f696d672e736869656c64732e696f2f3a6c6963656e73652d6d69742d626c75652e7376673f7374796c653d666c61742d737175617265)  
[MIT](http://opensource.org/licenses/mit-license.ph)