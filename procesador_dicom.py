import os
import cv2
import pydicom
import numpy as np
import pandas as pd


class ProcesadorDICOM:

    def __init__(self, carpeta_dicom, carpeta_salida):

        # Guardar rutas de carpetas
        self.carpeta_dicom = carpeta_dicom
        self.carpeta_salida = carpeta_salida

        # Lista donde guardaremos los metadatos
        self.datos = []

    def cargar_archivos(self):

        # Obtener lista de archivos de la carpeta
        archivos = os.listdir(self.carpeta_dicom)

        # Recorrer cada archivo
        for archivo in archivos:

            # Crear ruta completa
            ruta = os.path.join(self.carpeta_dicom, archivo)

            try:

                # Leer archivo DICOM
                dicom = pydicom.dcmread(ruta)

                # Extraer metadatos
                metadata = {

                    "PacienteID":
                    getattr(dicom, "PatientID", "No disponible"),

                    "NombrePaciente":
                    str(getattr(dicom, "PatientName", "No disponible")),

                    "StudyInstanceUID":
                    getattr(dicom, "StudyInstanceUID", "No disponible"),

                    "DescripcionEstudio":
                    getattr(dicom, "StudyDescription", "No disponible"),

                    "FechaEstudio":
                    getattr(dicom, "StudyDate", "No disponible"),

                    "Modalidad":
                    getattr(dicom, "Modality", "No disponible"),

                    "Filas":
                    getattr(dicom, "Rows", "No disponible"),

                    "Columnas":
                    getattr(dicom, "Columns", "No disponible")
                }

                try:

                    # Obtener imagen DICOM
                    imagen = dicom.pixel_array

                    # Calcular intensidad promedio
                    intensidad_promedio = np.mean(imagen)

                    # Guardar intensidad en metadata
                    metadata["IntensidadPromedio"] = intensidad_promedio

                    # Normalizar imagen a 0-255
                    imagen_normalizada = cv2.normalize(
                        imagen,
                        None,
                        0,
                        255,
                        cv2.NORM_MINMAX
                    ).astype(np.uint8)

                    # Ecualizar histograma
                    imagen_ecualizada = cv2.equalizeHist(
                        imagen_normalizada
                    )

                    # Detectar bordes con Canny
                    bordes = cv2.Canny(
                        imagen_ecualizada,
                        100,
                        200
                    )

                    # Nombre base del archivo
                    nombre_base = os.path.splitext(archivo)[0]

                    # Guardar imagen ecualizada
                    cv2.imwrite(
                        os.path.join(
                            self.carpeta_salida,
                            f"{nombre_base}_ecualizada.png"
                        ),
                        imagen_ecualizada
                    )

                    # Guardar imagen de bordes
                    cv2.imwrite(
                        os.path.join(
                            self.carpeta_salida,
                            f"{nombre_base}_bordes.png"
                        ),
                        bordes
                    )

                except Exception as e:

                    # Si el archivo no tiene imagen
                    metadata["IntensidadPromedio"] = "Sin imagen"

                # Guardar metadata en lista
                self.datos.append(metadata)

            except Exception as e:

                print(f"Error leyendo {archivo}: {e}")

    def crear_dataframe(self):

        # Crear DataFrame
        df = pd.DataFrame(self.datos)

        return df