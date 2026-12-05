#Test to get information of a webpage using a simple API (https://openbookrank.com/en/open-data)
#Date: 05/12/2026

#---IMPORTS---#
import requests

#---VARIABLES AND CONSTANTS---#
base_url = "https://openbookrank.com/api/v1/authors/"

#---FUNCTIONS---#
def get_author_data(auth_name):
    url = base_url + auth_name + ".json"
    print(url)
    try:
        response = requests.get(url)

        if response.status_code == 200:
            posts = response.json()
            return posts
        else:
            print('Error:', response.status_code)
            return None

    except requests.exceptions.RequestException as e:
        print('Error:', e)
        return None

def get_best_book(books):
    best_index = 0
    best_score = 0
    for i in range(0, len(books)):
        if books[i]["score"] > best_score:
            best_score = books[i]["score"]
            best_index = i

    return books[best_index]

def parse_data(data):
    if data == None:
        print("Data could not be obtained.")
    else:
        print("-----\nNAME: " + data["name"])
        best_book = get_best_book(data["books"])
        print("BEST BOOK: " + best_book["title"] + " (Score of " + str(best_book["score"]) + "/10)")
        print("YOU MAY ALSO LIKE: ")
        for similar in data["similar"]:
            print("> " + similar["name"])
        print("-----")

#---MAIN---#
def main():
    print("---GET AUTHOR DATA---")
    while True:
        auth_name = input("Please write the name of the author, all in small caps and separated with '-' (for example, brandon-sanderson): ")
        match auth_name:
            case "CLOSE":
                print("---END OF PROGRAM---")
                break
            case _:
                data = get_author_data(auth_name)
                parse_data(data)

if __name__ == '__main__':
    main()