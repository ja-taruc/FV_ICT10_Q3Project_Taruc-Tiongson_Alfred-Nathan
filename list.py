from js import document 

players = [
    "Akingson Jake Andes", 
    "Fil Claren Ayala", 
    "Martina Alexandra Cabrillos", 
    "Mary Bernadette Daed", 
    "Gabrielle Damondamon", 
    "Mike De Jesus", 
    "Joseph Wilson Deray", 
    "Audrey Anne Dumaguing", 
    "Pauline Denise Ecraela",
    "Zion Margaret Fabul", 
    "Margaux Alaina Ferrer", 
    "Victor Carlo Gorom",
    "Nathan Anthony Mari Grande", 
    "John Vincent Ligas", 
    "Marley Summer Manese",
    "Cyrenne Grace Mendez", 
    "Danielle Aleena Noble", 
    "Riso Salapunen",
    "Ashley Kirsten Santos", 
    "Alexander Tacan", 
    "John Alfred Taruc Jr.",
    "Kurt Gabriel Tenorio", 
    "Nathan Anthony Tiongson", 
    "Aurora Ishtar Ubana",
    "Alexi Avionne Villanueva", 
    "Jarix Johnuay Zales"
]

def show_players(event):

    html_content = "" # This is where the list of players will be stored in HTML
    for p in players:
        html_content += f"<li>{p}</li>" # This will add each player in the list as a list item in HTML
    

    document.getElementById("list").innerHTML = html_content # This gets the result of the list and displays it in the container of HTML