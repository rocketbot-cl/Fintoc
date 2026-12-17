



# Fintoc
  
Module to interact with Fintoc from Rocketbot through its REST API.  

*Read this in other languages: [English](Manual_Fintoc.md), [Português](Manual_Fintoc.pr.md), [Español](Manual_Fintoc.es.md)*
  
![banner](imgs/Banner_Fintoc.png)
## How to install this module
  
To install the module in Rocketbot Studio, it can be done in two ways:
1. Manual: __Download__ the .zip file and unzip it in the modules folder. The folder name must be the same as the module and inside it must have the following files and folders: \__init__.py, package.json, docs, example and libs. If you have the application open, refresh your browser to be able to use the new module.
2. Automatic: When entering Rocketbot Studio on the right margin you will find the **Addons** section, select **Install Mods**, search for the desired module and press install.  

## How to use this module

1. You must previously obtain the link_token of the links that have connected to your Fintoc account. Queries on the links that are made from the module will always return the link_token with Null value, so you can not get the link_token of a link that has already been connected. These link_token can only be obtained once, if the link_token is lost, you must reconnect the link with your Fintoc account. 
2. In order to connect, you will need to consult your Secret key from the API Keys section of your Fintoc account.


## Description of the commands

### Login Fintoc
  
Connect with Fintoc using your Secret Key
|Parameters|Description|example|
| --- | --- | --- |
|Secret Key|Fintoc Secret Key|sk_test_9c8d8CeyBTx1VcJzuDgpm4H-bywJCeSx|
|Connection timeout (sec)|Maximum time to establish a connection with Fintoc, in seconds. Default 30 seconds.|30|
|Assign result to variable|Assign connection result to variable|result|

### List Links
  
Lists all the Links you have created. The listed Links are returned in order, with the last Link created being the first.
|Parameters|Description|example|
| --- | --- | --- |
|Link Status|A string that contains the status of the Links you want in the response.|active|
|Get only the ID|Check to get only the ID and not all the information of the links.|True|
|Assign result to variable|Assign connection result to variable|result|

### Retrieve Link
  
Get the details of a Link, including associated accounts and their balances.
|Parameters|Description|example|
| --- | --- | --- |
|Link Token|Token of the Link to be obtained.|link_Q0xVGPvijElLRMwE_token_FhsFVurz5q5FycHA5xxhTpzX|
|Assign result to variable|Assign connection result to variable|result|

### List Invoices
  
List all invoices
|Parameters|Description|example|
| --- | --- | --- |
|Link Token|Token of the Link that contains the Invoices to list.|link_Q0xVGPvijElLRMwE_token_FhsFVurz5q5FycHA5xxhTpzX|
|Assign result to variable|Assign connection result to variable|result|

### List Accounts
  
List all accounts associated to a Link
|Parameters|Description|example|
| --- | --- | --- |
|Link Token|Token of the Link that contains the Accounts to list.|link_Q0xVGPvijElLRMwE_token_FhsFVurz5q5FycHA5xxhTpzX|
|Get only the ID|Check to get only the ID and not all the information of the accounts.|True|
|Assign result to variable|Assign connection result to variable|result|

### Retrieve Account
  
Retrieve an account by its ID.
|Parameters|Description|example|
| --- | --- | --- |
|Account ID|ID of the account to be retrieved.|acc_qNDRKQeTpbAKvpnW|
|Link Token|Token of the Link that contains the Accounts to list.|link_Q0xVGPvijElLRMwE_token_FhsFVurz5q5FycHA5xxhTpzX|
|Assign result to variable|Assign connection result to variable|result|

### List Movements
  
Retrieve a list of movements from a given account.
|Parameters|Description|example|
| --- | --- | --- |
|Account ID|ID of the account from which you want to get the movements.|acc_qNDRKQeTpbAKvpnW|
|Link Token|Link Token associated with the account from which you want to get the movements.|link_Q0xVGPvijElLRMwE_token_FhsFVurz5q5FycHA5xxhTpzX|
|Get only the ID|Check to get only the ID and not all the information of the accounts.|True|
|Assign result to variable|Assign connection result to variable|result|

### Retrieve Movement
  
Retrieve a movement by its ID and the ID of the account it belongs to.
|Parameters|Description|example|
| --- | --- | --- |
|Movement ID|Movement ID|mov_QEaeq4Hyq3PO8mWb|
|Account ID|Account ID which contains the movement|acc_qNDRKQeTpbAKvpnW|
|Link Token|Link Token associated with the account from which you want to get the movement.|link_Q0xVGPvijElLRMwE_token_FhsFVurz5q5FycHA5xxhTpzX|
|Assign result to variable|Assign connection result to variable|result|
