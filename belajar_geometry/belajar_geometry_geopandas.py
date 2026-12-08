#Import dan install dulu Library Geopandas
import geopandas
#Import library Dataset GeoPandas
from geodatasets import get_path

print("------------------------------------------------------------\n")

program_name = "Belajar GeoMetry GeoPandas Pemula"
print("Program Name:", program_name)

instructor_tech = "Ananda Rauf Maududi"
print("Instructor Tech:", instructor_tech)

learn_date = "08 December 2026"
print("Learning Date:", learn_date)

print("------------------------------------------------------------\n")


class ContohDatasetPeta:
    def __init__(self, dataset_name="nybb"):
        # Menyimpan nama dataset bawaan geodatasets (default: nybb / New York Borough Boundaries)
        self.dataset_name = dataset_name

    def muat_dataset(self):
        # Mengambil path file dataset (mendukung format seperti Shapefile, GeoJSON, atau GeoPackage)
        path_to_data = get_path(self.dataset_name)

        # Membaca data spasial ke dalam objek GeoDataFrame secara otomatis
        gdf = geopandas.read_file(path_to_data)

        print("Success load GeoMetry!")
        return gdf


if __name__ == "__main__":
    # Membuat instance dari class ContohDatasetPeta
    peta = ContohDatasetPeta(dataset_name="nybb")

    # Menjalankan method muat_dataset() untuk membaca data peta
    data_peta = peta.muat_dataset()

    # Menampilkan 5 baris awal beserta kolom geometri
    print(data_peta.head())