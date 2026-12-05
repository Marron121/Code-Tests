#Test to get information of a webpage using a simple API.
#Date: 05/12/2026

#---IMPORTS---#
import requests

#VARIABLES AND ONSTATS
base_url = "https://openbookrank.com/api/v1/authors/"

def get_author_data(auth_name):
    url = base_url + auth_name + ".json"
    try:
        response = requests.get(url)

        if response.status_code == 200:
            posts = response.json()
            print(posts)
        else:
            print('Error:', response.status_code)

    except requests.exceptions.RequestException as e:
        print('Error:', e)

def main():
    get_author_data("brandon-sanderson")

if __name__ == '__main__':
    main()