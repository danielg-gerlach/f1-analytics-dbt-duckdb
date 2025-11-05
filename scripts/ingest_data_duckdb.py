import duckdb
import os
import glob

def ingest_data():
    """
    
    """
    con = duckdb.connect('f1_warehouse.db')

    con.execute("CREATE SCHEMA IF NOT EXISTS raw")

    path = 'data/raw'
    try:
        csv_files = glob.glob(os.path.join(path, '*.csv'))
        
    except Exception as e:
        print(f"Fehler beim Finden der Dateien: {e}")
        con.close()
        return
    
    if not csv_files:
        print(f"Keine CSV-Dateien im Ordner {path} gefunden.")
        con.close()
        return
    
    print(f"{len(csv_files)} CSV-Dateien gefunden. Beginne Import...")
    
    for file in csv_files:
        table_name = os.path.basename(file).split('.')[0]

        try:
            sql_command = f"CREATE OR REPLACE TABLE raw.{table_name} AS SELECT * FROM read_csv_auto('{file}', header=True)"
            con.execute(sql_command)
            print(f"Tabelle 'raw.{table_name}' erfolgreich aus {file} erstellt.")
        except Exception as e:
            print(f"Fehler beim Laden von {file} in raw.{table_name}: {e}")
            
    con.close()
    print("Daten-Import abgeschlossen.")
    
if __name__ == "__main__":
    ingest_data()
    
