
from ConnectionConfig import ConnectionConfig
import duckdb
import logging
import csv
import argparse

logging.basicConfig(format='%(asctime)s - %(levelname)s - %(name)s : %(message)s', level=logging.DEBUG, force=True, datefmt='%m/%d/%Y %I:%M:%S')


class ABAPWhereUsedListExport:

    def __init__(self, connection_config, input_directory, output_directory):
        self.connection_config = connection_config
        self.connection = None
        self.tables_to_export = []
        self.messages = []
        self.input_directory = input_directory
        self.output_directory = output_directory
        self.logger = logging.getLogger(self.__class__.__name__)
        self.logger.setLevel(level=logging.INFO)
        self.duckdb = None

 
    def connect_to_s4h(self) -> bool:
        if self.connection:
            return True

        self.connection = self.connection_config.get_rfc_connection()
        return True
    
    def connect_to_duckdb(self):
        if self.duckdb == None:
            self.duckdb = duckdb.connect("abap-where-used-list.db")
        

    def process_sql_file(self, file_name):
        self.connect_to_duckdb()
        if file_name.endswith(".sql"):
            sql_file = f"./sql/{file_name}"
            print(f"Processing {sql_file}")
            file_reader = open(sql_file, "r", encoding="utf-8")
            sql_string = file_reader.read()

            sql_commands = sql_string.split(";")

            for sql_command in sql_commands:
                sql_command_start = sql_command.strip().split("\n")[0]
                print(sql_command_start)
                self._execute(sql_command)
        else:
            print(f"File {file_name} does not have .sql as file extension!")


    def _execute(self, sql):
        self.duckdb.execute(sql)

    def read_s4h(self, object_classes, tables):
        self.connect_to_s4h()
        
        csv_header = ['ENTITY_NAME', 'OBJ_TYPE', 'OBJ_NAME', 'SUB_TYPE','SUB_NAME','APPL_TYPE','APPL_NAME','OBJECT','ENCL_OBJEC','OBJECT_CLS','USED_OBJ','USED_ENCL','USED_CLS','OBJECT_ROW','TEXTLINE','SOURCE','PROGRAM','MODIFIED','CNTND','MARK','COMPRESS','NOT_SHOW','POINTER','RAHMEN','LAST','EXT_FORM','DYNAMIC','OBJ_STATE','GRADE','FULL_NAME']
        IT_OBJECT_TYPE = []

        for objcls in object_classes:
            IT_OBJECT_TYPE.append( {"OBJ_TYPE" : objcls})

        csv_filename = "csv/data.csv"

        with open(csv_filename, mode='w', newline='', encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=csv_header)
            writer.writeheader()  # Write header row   
            for table in tables:
                self.logger.info(f" table: {table}")

                it_objects = [ {'OBJECT' : f'{table}'} ]
                
                function_call = self.connection.call('Z_BFM_TABLE_CROSSREF', 
                                                                IT_OBJECTS = it_objects,
                                                                IT_OBJECT_TYPE = IT_OBJECT_TYPE )

                ref_data_table = function_call['ET_DATA']     

                writer.writerows(ref_data_table)  # Write data rows

        self.logger.info(f"end")


    def add_data_to_db(self):
        self.process_sql_file("create-tables-views.sql")


def main(read_s4h: bool, create_db : bool, object_classes, tables ):


    where_use_list_exporter = ABAPWhereUsedListExport(ConnectionConfig().get_from_environment(), None, None)


    if read_s4h:
        where_use_list_exporter.read_s4h(object_classes, tables=tables)
 
    if create_db:
        where_use_list_exporter.add_data_to_db()


if __name__ == "__main__":
    try:
        parser = argparse.ArgumentParser(description="Get Where Used List from S4H System")
        parser.add_argument("-r", "--read_s4h", action='store_true', help="Reads where-used-list from S4H system. Only available for ER1")
        parser.add_argument("-c", "--create_db", action='store_true', help="Creates new database and imports current data.csv file")
        parser.add_argument("-o", "--object_types", default=['DV', '1F', '1P', 'OC', 'OI', 'DH' ] )
        parser.add_argument("-t", "--tables", default=['CSKA', 'CSKB', 'MARA', 'MAKT', 'VBAK',  'VBAP',  'LFA1',  'LFB5', 'LFBK', 'KNA1',  'KNB1', 'KNAS', 'KNB4', 'KNB5', 'VBRK',  'VBFA',  'T001W',  'AFIH',  'AFKO',  'EKKO',  'EKKN', 'EKPA',
                                                        'EKPO',  'VBEP', 'LIPS', 'MATDOC',  'LIKP',  'MARC',  'MARD',  'STKO',  'STPO',  'QMEL',  'AFPO',  'RESB',  'MAKT',  'T001',  'ACDOCA', 'EKET', 'VBRP', 'EQUI', 'EQUZ', 'EQKT', 'T024I', 
                                                        'T370T', 'T370U', 'T370Z', 'ILOA', 'CDPOS', 'CDHDR', 'MAKT', 'TVKO', 'BSEG', 'BKPF', 'ACDOCB', 'I_MATERIAL', 'I_PRODUCT', 'I_SALESORDER', 'I_SALESQUOTATION', 'I_SALESDOCUMENT', 'I_SUPPLIER',
                                                        'I_PURCHASEORDER', 'KNVV', 'KNVK', 'KNVP', 'SKAT', 'T001K', 'SKB1', 'VTTK', 'VTTP', 'MARV', 'MARM', 'I_PRODUCT', 'I_MATERIAL', 'I_PURCHASEORDERITEM', 'I_PURCHASEORDERSUPPLIERADDRESS', 
                                                        'I_PURCHASINGCATEGORY', 'I_PURCHASINGCATEGORYMATLGROUP', 'I_PURCHASINGGROUP', 'I_RETAILSTOREUSERASSIGNMENT', 'BSIK_VIEW', 'TCURX', 'BSAK_VIEW', 'JEST', 'JCDS', 'IHPA',  'IFLOT', 'IFLOTX'] )

        args = parser.parse_args()

        main(args.read_s4h, args.create_db, args.object_types, args.tables)
    except Exception as e:
        print(e)
