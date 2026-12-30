



# Newbucks
  
Manage electronic invoices, suppliers and payments, and sync with the DIAN from Newbucks.  

*Read this in other languages: [English](Manual_Newbucks.md), [Português](Manual_Newbucks.pr.md), [Español](Manual_Newbucks.es.md)*
  
![banner](imgs/Banner_Newbucks.png o jpg)
## How to install this module
  
To install the module in Rocketbot Studio, it can be done in two ways:
1. Manual: __Download__ the .zip file and unzip it in the modules folder. The folder name must be the same as the module and inside it must have the following files and folders: \__init__.py, package.json, docs, example and libs. If you have the application open, refresh your browser to be able to use the new module.
2. Automatic: When entering Rocketbot Studio on the right margin you will find the **Addons** section, select **Install Mods**, search for the desired module and press install.  


## Description of the commands

### Connect to Newbucks
  
This command allows you to connect to Newbucks by indicating your API Key and User ID.
|Parameters|Description|example|
| --- | --- | --- |
|Newbucks API Key|Newbucks API key used for the connection.|nb_...|
|User ID|Newbucks User ID.|00000000-0000-4000-a000-000000000000|
|Connection timeout (sec)|Maximum seconds to establish the connection with Newbucks. Default 30.|30|
|Response timeout (sec)|Maximum seconds to wait for the connection response. Default 60 (1 min). If exceeded, the command raises an error.|60|
|Assign result to variable|Name of the variable where the result of the execution of the command will be assigned.|result|

### List Invoices
  
Get a list of invoices from Newbucks
|Parameters|Description|example|
| --- | --- | --- |
|Tenant ID|Tenant ID.|00000000-0000-4000-a000-000000000000|
|Search|Text to search in invoices|Search|
|Year|Filter by year, e.g. 2026|2026|
|Supplier|Filter by supplier|Supplier|
|Type|Filter by invoice type|Type|
|Sent|Filter by sent status|Select sent|
|Limit|Maximum number of invoices to return|50|
|Offset|Number of invoices to skip (pagination)|0|
|Connection timeout (sec)|Maximum seconds to establish the connection with Newbucks. Default 30.|30|
|Response timeout (sec)|Maximum seconds to wait for the response. Default 60 (1 min). If exceeded, the command raises an error.|60|
|Assign result to variable|Variable where the result will be stored.|result|

### List Suppliers
  
List the suppliers of a tenant
|Parameters|Description|example|
| --- | --- | --- |
|Tenant ID|The ID of the tenant whose suppliers will be listed|00000000-0000-4000-a000-000000000000|
|Connection timeout (sec)|Maximum seconds to establish the connection with Newbucks. Default 30.|30|
|Response timeout (sec)|Maximum seconds to wait for the response. Default 60 (1 min). If exceeded, the command raises an error.|60|
|Assign result to variable|Variable where the result will be stored.|result|

### Upload Invoice
  
Upload an invoice to the system
|Parameters|Description|example|
| --- | --- | --- |
|Tenant ID|The ID of the tenant that will receive the invoice|00000000-0000-4000-a000-000000000000|
|File path|Path of the ZIP file to upload|C:/invoices/invoice.zip|
|Connection timeout (sec)|Maximum seconds to establish the connection with Newbucks. Default 30.|30|
|Response timeout (sec)|Maximum seconds to wait for the response. Default 300 (5 min). If exceeded, the command raises an error.|300|
|Assign result to variable|Variable where the result will be stored.|result|

### Get Invoice
  
Get an invoice from the system
|Parameters|Description|example|
| --- | --- | --- |
|Tenant ID|The ID of the tenant that owns the invoice|00000000-0000-4000-a000-000000000000|
|Invoice ID|The ID of the invoice to retrieve|Invoice ID|
|Connection timeout (sec)|Maximum seconds to establish the connection with Newbucks. Default 30.|30|
|Response timeout (sec)|Maximum seconds to wait for the response. Default 60 (1 min). If exceeded, the command raises an error.|60|
|Assign result to variable|Variable where the result will be stored.|result|

### List Payable Invoices
  
List all pending invoices
|Parameters|Description|example|
| --- | --- | --- |
|Tenant ID|The ID of the tenant whose payable invoices will be listed|00000000-0000-4000-a000-000000000000|
|Include paid|Also include invoices that are already paid|False|
|Connection timeout (sec)|Maximum seconds to establish the connection with Newbucks. Default 30.|30|
|Response timeout (sec)|Maximum seconds to wait for the response. Default 60 (1 min). If exceeded, the command raises an error.|60|
|Assign result to variable|Variable where the result will be stored.|result|

### Mark Invoice as Paid
  
Mark an invoice as paid
|Parameters|Description|example|
| --- | --- | --- |
|Tenant ID|The ID of the tenant that owns the invoice|00000000-0000-4000-a000-000000000000|
|Invoice ID|The ID of the invoice to mark as paid|Invoice ID|
|Amount paid|Amount to register as paid. If it matches the total, the invoice is set as paid with a balance of 0.|119000.50|
|Payment date|Payment date (YYYY-MM-DD). If left empty, the current date is used|2026-10-30|
|Payment method|Code of the method used to pay the invoice (e.g. 10 cash, 31 transfer, 42 bank deposit). Optional if left empty, 42 is used. It replaces the method the invoice came with.|42|
|Connection timeout (sec)|Maximum seconds to establish the connection with Newbucks. Default 30.|30|
|Response timeout (sec)|Maximum seconds to wait for the response. Default 300 (5 min). If exceeded, the command raises an error.|300|
|Assign result to variable|Variable where the result will be stored.|result|

### Summary and statistics
  
Get the summary and invoice statistics of a tenant
|Parameters|Description|example|
| --- | --- | --- |
|Tenant ID|The ID of the tenant whose summary is retrieved|00000000-0000-4000-a000-000000000000|
|Period|Summary period (optional)|Period|
|Evaluation date|Evaluation date, e.g. 2026-10-01 (optional)|2026-10-01|
|Comparison date|Comparison date, e.g. 2026-09-01 (optional)|2026-09-01|
|Connection timeout (sec)|Maximum seconds to establish the connection with Newbucks. Default 30.|30|
|Response timeout (sec)|Maximum seconds to wait for the response. Default 60 (1 min). If exceeded, the command raises an error.|60|
|Assign result to variable|Variable where the result will be stored.|result|

### ERP Integration Status
  
Check whether an ERP (Siigo, Alegra, World Office or Loggro) is connected
|Parameters|Description|example|
| --- | --- | --- |
|Tenant ID|The ID of the tenant whose integration is checked|00000000-0000-4000-a000-000000000000|
|ERP|The ERP whose connection is to be checked|Siigo, Alegra, World Office, Loggro|
|Connection timeout (sec)|Maximum seconds to establish the connection with Newbucks. Default 30.|30|
|Response timeout (sec)|Maximum seconds to wait for the response. Default 60 (1 min). If exceeded, the command raises an error.|60|
|Assign result to variable|Variable where the result will be stored. Example {"connected"false,"username"null}|result|

### Custom Request
  
Call any endpoint of the Newbucks API
|Parameters|Description|example|
| --- | --- | --- |
|Method|HTTP method of the request|GET, POST, PUT, PATCH, DELETE|
|Tenant ID|Tenant ID (optional)|00000000-0000-4000-a000-000000000000|
|Route|Endpoint route, without the base URL|/invoices/stats|
|Query|Extra URL parameters in JSON format (optional)|{"include_paid":"true"}|
|Body|Data to send in JSON format (optional, not used with GET)|{"amount":119000}|
|Connection timeout (sec)|Maximum seconds to establish the connection with Newbucks. Default 30.|30|
|Response timeout (sec)|Maximum seconds to wait for the response. Default 60 for GET and 300 for other methods. If exceeded, the command raises an error.|300|
|Assign result to variable|Variable where the API response will be stored|result|
