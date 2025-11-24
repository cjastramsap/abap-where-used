# ABAP Where Used List 

In an S4H system, you can get a "Where Used List" (WUL) for a table or CDS View. As an example I use table CSKB.

When you use SE11 to inspect the table properties, there is a button for the WUL.

![alt text]( img/where-used-button.png "Where Used List")

When you place the cursor on the table name and press the the button, you get a configuration dialog, where you can select for which development objects the WUL will be created.

![alt text]( img/where-used-config.png "Configuration Dialog")

After some time you get resulting list where the table has been used.

![alt text]( img/where-used-result.png "Configuration Dialog")


#  Automation

When you debug the ABAP source code which shows the WUL, you find that the ABAP funtion module (FM) ```RS_EU_CROSSREF``` does most of the work to get the WUL. But there is also done some postprocessing of the results. Therefore I have written the ABAP FM  [```Z_BFM_TABLE_CROSSREF```](../abap/z_bfm_table_crossref.abap) in SAP system ER1. The FM creates the WUL, does the postprocessing and it can be called from Python via the PyRfc package.


# Analysis

### Two examples for analysis for use in ABAP classes

I have created the list for several tables and then imported into a DuckDB instance. By defining a view for the object type 'CLAS', I can find tables which are used in a method of an ABAP class.

The first examples shows a connection for tables EQUI, IHPA and IFLOT as they are used in the method GET_BUSINESS_PARTNER of class /ACI/CL_EUIPMENT_SERVICE 
There is also a connection for tables EQUI, IFLOTX, EQKT, EQUZ, ILOA and IFLOT because they are used in method GET_OBJECT_DESCRIPTION. 

![alt text]( img/example_1.png "Example 1")

Using the same type of analysis, example 2 shows connections for tables ILOA, QMEL and JEST and for tables IHPA and QMEL.


![alt text]( img/example_2.png "Example 2")

# Filter

We can filter for the following object types

 
|     |         |                               |
| --- | ------- | ----------------------------- |
| OC  | CLASOC  | Classes                       |
| OI  | INTFOI  | Interfaces                    |
| 1P  | PROG1P  | Programme                     |
| 1F  | PROG1F  | Funktionsgruppen              |
| 1T  | PROG1T  | Typgruppen                    |
| DF  | DDLSDF  | Data Definitions              |
| YT  | WDYNYT  | Web Dynpro Components         |
| WO  | WAPAWO  | BSP Applications              |
| FF  | FUGRFF  | Function Module Interfaces    |
| PS  | PROGPS  | Screens                       |
| DD  | DOMADD  | Domains                       |
| DE  | DTELDE  | Data Elements                 |
| DS  | TABLDS  | Structures                    |
| DT  | TABLDT  | Database Tables               |
| DA  | TTYPDA  | Table Types                   |
| DV  | VIEWDV  | Views                         |
| ME  | UENOME  | Entity Types                  |
| DL  | ENQUDL  | Lock Objects                  |
| DH  | SHLPDH  | Search Helps                  |
| DU  | SQSCDU  | DB Procedure Proxies          |
| 3I  | WEBI3I  | Service Definitions           |
| KI  | PINFKI  | Package Interfaces            |
| L   | LDBAL   | Logical Databases             |
| GE  | ECATGE  | Test Scripts                  |
| GD  | ECTDGD  | Test Data Container           |
| B   | SUSOB   | Authorization Objects         |
| A   | DIALA   | Dialog Modules                |
| 6B  | SCP26B  | Business Configuration Sets   |
| Q4N | AOBJTYP | Archiving Objects             |
| Q01 | AUTH    | Authorization Fields          |
| Q0A | BDEFBDO | Behavior Definitions          |
| Q0F | BOBF    | BOPF Business Objects         |
| Q0G | BOBX    | BOPF Enhancement Objects      |
| Q52 | CDBO    | Customer Data Browser Objects |
| Q3V | CHDOCHD | Change Document Objects       |
| Q0T | DDLXEX  | Metadata Extensions           |
| DRL | DRULDRL | Dependency Rules              |
| Q0U | DTDCDF  | Dynamic Caches                |
| Q5W | PDWS    | Business Workflows            |
| Q6F | SE61DC  | Documentation (SAP Script)    |
| Q1N | SKTDTYP | Knowledge Transfer Documents  |
| Q24 | TOBJTOB | Transport Object Definitions  |
 
















































































