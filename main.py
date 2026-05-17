from procesador_dicom import ProcesadorDICOM

# Crear objeto de la clase
procesador = ProcesadorDICOM(
    "dicom_files",
    "output"
)

# Cargar y procesar archivos
procesador.cargar_archivos()

# Crear DataFrame
df = procesador.crear_dataframe()

# Mostrar DataFrame
print(df)

# Guardar CSV
df.to_csv(
    "metadata_dicom.csv",
    index=False
)

print("\nProceso terminado correctamente.")