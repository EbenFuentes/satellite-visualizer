import requests
import datetime
import os

# Define the URL for the current SEM Almanac (.txt format)

#here you can manually input the yr / archive file number (ranging from 001-999) to select whichever sem you want
#almanac/YYYY/Sem/NNN.al3 is the format for a specific date, where NNN is the archive file number. The archive file number is the day of the year. (001-366)

#url = "https://www.navcen.uscg.gov/sites/default/files/gps/almanac/2024/Sem/001.al3"
#to fetch the current sem_almanac file:
#url = "https://www.navcen.uscg.gov/sites/default/files/gps/almanac/current_sem.al3"

def retrieve_sem_almanac(date_str):
    """
    Retrieves the SEM Almanac for a given date.

    Args:
        date_str (str): Date in "YYYY-MM-DD" Format.
    
    Saves the file as 'current_sem.txt'.
    If no file is found for the given date, retrieves the current SEM Almanac instead (current date).
    """

    date_obj = datetime.datetime.strptime(date_str, "%Y-%m-%d")
    year = date_obj.year
    day_of_year = date_obj.timetuple().tm_yday

    # format day of year as 3 digit string
    nnn = f"{day_of_year:03d}"

    # URL for archived SEM Almanac
    archive_url = f"https://www.navcen.uscg.gov/sites/default/files/gps/almanac/{year}/Sem/{nnn}.al3"
    print(f"Attempting to download SEM Almanac from: {archive_url}")

    # Set correct path for dop-data-gen/
    base_dir = os.path.dirname(os.path.abspath(__file__))
    save_path = os.path.join(base_dir, "current_sem.txt") # save current_sem.txt in current directory

    # Send GET request to URL
    response = requests.get(archive_url)

    # If the archive file doesn't exist, fall back to the current SEM Almanac
    if response.status_code == 404:
        print(f"Archived file not found. Using current SEM Almanac instead.")
        archive_url = "https://www.navcen.uscg.gov/sites/default/files/gps/almanac/current_sem.al3"
        response = requests.get(archive_url)
    
    if response.status_code == 200:
        with open(save_path, "w") as file:
            file.write(response.text)
        print("File downloaded and saved as 'current_sem.txt'")
        return save_path
    else:
        print(f"Failed to retrieve the file. Status code: {response.status_code}")
        return None
