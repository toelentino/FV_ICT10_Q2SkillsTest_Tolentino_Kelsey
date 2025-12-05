from pyscript import display

#dictionary area with the club information
clubs = {
    "Glee Club": {
        "Description": "Offers different vocal techniques and exercises, for students who have a passion for singing.",
        "Meeting Time": "Mondays and Fridays at 03:00-04:30 PM",
        "Club Moderator": "Mr. Denver Martin",
        "Number of Members": 30
    },
    "Math Club": {
        "Description": "Provides opportunities to develop creative and inventive faculties.",
        "Meeting Time": "Mondays at 02:30-03:00 PM",
        "Club Moderator": "Mr. Nicole Gabuya",
        "Number of Members": 15
    },
    "Communication Arts Club": {
        "Description": "Improves communication skills through debates, public speaking, and journalism.",
        "Meeting Time": "Wednesdays and Fridays at 03:00-04:00 PM",
        "Club Moderator": "Ms. Yannis Fernandez",
        "Number of Members": 18
    },
    "Marching Band": {
        "Description": "Instrumental performances and parades.",
        "Meeting Time": "Tuesdays and Wednesdays at 03:00-04:30 PM",
        "Club Moderator": "Mr. Emilio Alumno",
        "Number of Members": 35
    },
    "Dance Club": {
        "Description": "Emphasizes high energy, music, and offers social experience.",
        "Meeting Time": "Tuesdays at 03:00-05:00 PM",
        "Club Moderator": "Mr. Alfred Cases",
        "Number of Members": 27
    },
    "Science Club": {
        "Description": "Explores experiments, research, and scientific discussions.",
        "Meeting Time": "Tuesdays at 03:00-04:00 PM",
        "Club Moderator": "Ms. Jameelyn Maramag",
        "Number of Members": 15
    }
}

def show_club(club_name: str):
    # This function looks up a club by name in the dictionary, builds an HTML string with its details, and displays it inside the 'clubInfo' section of the webpage.

    if club_name in clubs:
        info = clubs[club_name]
        html = f"<h3>{club_name}</h3>"
        for key, value in info.items():
            html += f"<p><strong>{key}:</strong> {value}</p>"
        display(html, target="clubInfo")
    else:
        display("<p>Club not found.</p>", target="clubInfo")