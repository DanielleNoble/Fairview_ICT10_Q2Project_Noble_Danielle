from pyscript import display, document

# Club_Keys = ["club_name", "club_description", "club_meetings", "club_location", "club_moderator", "club_number_of_members"] #this is so we can use the same keys for all clubs

# SCValues = ["Science Club", "A club for science enthusiasts", "Tuesdays (3:00pm - 4:00pm), Fridays (2:00pm - 3:00pm)", "Room 404", "Ms. Jameelyn Maramag", "18"]
# SClub = dict(zip(Club_Keys, SCValues)) #to combine the keys and values into a dictionary
# display(SClub)

# DCValues = ["Dance Club", "A club for dance lovers", "Tuesday 03:00 - 05:00 PM", "Theatre", "Mr. Alfred Cases", "20"]
# DClub = dict(zip(Club_Keys, DCValues)) #to combine the keys and values into a dictionary
# display(DClub)

# CACValues = ["Comunication Arts", "A club for people who love arts", "Wednesday and Friday (03:00 - 04:00PM)", "Room 406", "Ms. Yannis Fernandez", "23"]
# CAClub = dict(zip(Club_Keys, CACValues)) #to combine the keys and values into a dictionary
# display(CAClub)

# MBCValues = ["Marching Band Club", "A club for those who want to make/play music", "Tuesday and Wednesday (03:00-4:30PM)", "Marching Band Room ", "Mr. John Paul Vergara", "42"]
# MBClub = dict(zip(Club_Keys, MBCValues)) #to combine the keys and values into a dictionary
# display(MBClub)

# VVValues = ["Volleyball Varsity", "A club for volleyball players", "Wednesday (3:00pm - 4:00pm)", "Quadrangle", "Mr. Adrian Ruiz", "23"]
# VVarsity = dict(zip(Club_Keys, VVValues)) #to combine the keys and values into a dictionary
# display(VVarsity)

# BVValues = ["Basketball Varsity", "A club for basketball players", "Monday (3:00pm - 5:00pm)", "Quadrangle", "Mr. Adrian Ruiz", "16"]
# BVarsity = dict(zip(Club_Keys, BVValues)) #to combine the keys and values into a dictionary
# display(BVarsity)

# Dictionary containing information for all clubs
clubs_info = {
"Science Club": {
"Description": "A club for science enthusiasts",
"Meetings": "Tuesdays (3:00pm - 4:00pm), Fridays (2:00pm - 3:00pm)",
"Location": "Room 404",
"Moderator": "Ms. Jameelyn Maramag",
"Number of Members": "18"
},
"Dance Club": {
"Description": "A club for dance lovers",
"Meetings": "Tuesday 3:00 - 5:00 PM",
"Location": "Theatre",
"Moderator": "Mr. Alfred Cases",
"Number of Members": "27"
},
"ComArts Club": {
"Description": "A club for people who love arts",
"Meetings": "Wednesday (03:00-4:30PM)",
"Location": "406",
"Moderator": "Ms. Yannis Fernandez",
"Number of Members": "23"
},
"Marching Band Club": {
"Description": "A club for those who want to make/play music",
"Meetings": "Tuesday and Wednesday (03:00-4:30PM)",
"Location": "Marching Band Room",
"Moderator": "Mr. John Paul Vergara",
"Number of Members": "42"
},
"Volleyball Varsity": {
"Description": "A club for volleyball players",
"Meetings": "Wednesday (3:00pm - 4:00pm)",
"Location": "Quadrangle",
"Moderator": "Mr. Adrian Ruiz",
"Number of Members": "23"
},
"Basketball Varsity": {
"Description": "A club for basketball players",
"Meetings": "Monday (3:00pm - 4:00pm)",
"Location": "Quadrangle",
"Moderator": "Mr. Adrian Ruiz",
"Number of Members": "16"
}
}

# Function to display club information when a club is selected
def display_club_info(e):
    selected_club = document.getElementById("club").value  # Get the selected club from the dropdown
    info = clubs_info.get(selected_club)

    if info:
        html_content = f"""
{selected_club}

Description: {info['Description']}

/Meeting Time: {info['Meetings']}

/Location: {info['Location']}

/Moderator:{info['Moderator']}

/Number of Members: {info['Number of Members']}

"""
        # Display the information in the designated area
        display(html_content, target="club_info_display")
    else:
        display("Please select a club to view information.", target="club_info_display")

