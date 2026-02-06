import streamlit as st 
import pandas as pd

albumNum = 0
album = ""
description = ""
favTracks = []
albumPicture = ""


def taylorAlbumSection():
    st.header("Which Taylor Swift album are you?")
    st.write("Hi fellow Swiftie! Take this quiz to see what your Taylor Swift album is!")
    
taylorAlbumSection()

albumNum = 0

def favSeason():
    season = st.radio( #NEW
        "What is your favorite season of the year?",
        key= "season",
        options=["Winter", "Spring", "Summer", "Fall"]
    )
    
    if season == ["Winter", "Fall"]:
        return 1
    elif season == ["Spring", "Summer"]:
        return 5
    return 0

season_points = favSeason()


def favHobby():
    hobby = st.selectbox( #NEW
        "What is your favorite hobby?",
        ("Reading", "Baking", "Running", "Traveling", "Gaming"),
        index = None, placeholder = "Select favorite hobby...",
    )

    if hobby == ["Reading", "Baking"]:
        return 4
    elif hobby == ["Running", "Traveling", "Gaming"]:
        return -1
    return 0
    
hobby_points = favHobby()


def hoursWithTS():
    time = st.number_input( #NEW
        "How many hours a day do you listen to Taylor Swift?", 0, 24)

    if time < 12:
        return 4
    elif time >= 12:
        return 3
    return 0

time_points = hoursWithTS()


def continentTravel():
    options = ["North America", "South America", "Asia", "Europe", "Africa", "Australia", "Antarctica"]
    selection = st.segmented_control( #NEW
        "Which continent(s) would you like to travel to? (select all that apply)", options, selection_mode = "multi"
        )
    if selection == ["North America" or "Asia" or "Africa" or "Antarctica"]:
        return 3
    elif selection == ["South America" or "Europe" or "Australia"]:
        return 4
    return 0

continent_points = continentTravel()


def favGenre():
    genre = st.radio( 
        "What is your favorite music genre?",
        options =["Country", "Pop", "Rock", "Alternative/Indie", "Other"]
    )
    
    if genre == ["Country" or "Alternative/Indie" or "Other"]:
        return 2
    elif genre == ["Pop" or "Rock"]:
        return 3
    return 0

genre_points = favGenre()

def likeTS():
    like = st.slider( #NEW
        "How much do you like Taylor Swift?", 0, 100, 0
    )

    if like < 20:
        return 3
    elif like < 40:
        return 1
    elif like < 60:
        return 2
    elif like <= 80:
        return 5
    return 0

like_points = likeTS()



def buttonPress():
    if st.button("Submit"):
        # Calculate albumNum INSIDE the function
        albumNum = season_points + hobby_points + time_points + continent_points + genre_points + like_points
            
        if albumNum < 1 or albumNum > 12:
            albumNum = 5 # album 5 is 1989, which is the most popular Taylor Swift album with the most popular songs (aka album 5 will be default if albumNum is not between 1-12 inclusive
            
        album = ""
        description = ""
        favTracks = []
        albumPicture = ""

        if albumNum == 1:
            album = "Taylor Swift"
            description = "Taylor Swift's first album released in 2006! Her country roots shine bright in her self-titled debut album, and its Taylor's Version is yet to be released!"
            favTracks = ["- Cold As You", "- The Outside", "- Mary's Song (Oh My My My)"]
            albumPicture = "WebDevLab01/Images/TSdebut.png"
        elif albumNum == 2:
            album = "Fearless (Taylor's Version)"
            description = "Taylor Swift's first re-recorded album with songs from The Vault released in 2021!"
            favTracks = ["- The Way I Loved You", "- The Other Side Of The Door", "- Mr. Perfectly Fine"]
            albumPicture = "WebDevLab01/Images/TSfearless.png"
        elif albumNum == 3:
            album = "Speak Now (Taylor's Version)"
            description = "Taylor Swift's third re-recorded album released in the middle of The Eras Tour in 2023."
            favTracks = ["- Back To December", "- Innocent", "- Haunted"]
            albumPicture = "WebDevLab01/Images/TSspeaknow.png"
        elif albumNum == 4:
            album = "Red (Taylor's Version)"
            description = "Taylor Swift's second re-recorded album released in 2021!"
            favTracks = ["- State Of Grace", "- Begin Again", "- All Too Well (10 Minute Version)"]
            albumPicture = "WebDevLab01/Images/TSred.png"
        elif albumNum == 5:
            album = "1989 (Taylor's Version)"
            description = "Taylor Swift's fourth re-recorded album released in 2023!"
            favTracks = ["- Out Of The Woods", "- Clean", "- Is It Over Now?"]
            albumPicture = "WebDevLab01/Images/TS1989.png"
        elif albumNum == 6:
            album = "reputation"
            description = "Taylor Swift's history-making album in response to ongoing social media hate in 2017. Before this album, she took a break from music for three years."
            favTracks = ["- Don't Blame Me", "- Getaway Car", "- Call It What You Want"]
            albumPicture = "WebDevLab01/Images/TSrep.jpg"
        elif albumNum == 7:
            album = "Lover"
            description = "Taylor Swift's ... album released in 2019."
            favTracks = ["- Cruel Summer", "- Death By A Thousand Cuts", "- Afterglow"]
            albumPicture = "WebDevLab01/Images/TSlover.jpg"
        elif albumNum == 8:
            album = "folklore"
            description = "Taylor Swift's ... released in 2020."
            favTracks = ["- seven", "- this is me trying", "- betty"]
            albumPicture = "WebDevLab01/Images/TSfolklore.jpg"
        elif albumNum == 9:
            album = "evermore"
            description = "Taylor Swift's sister album to 'folklore' released in 2021."
            favTracks = ["- champagne problems", "- ivy", "- cowboy like me"]
            albumPicture = "WebDevLab01/Images/TSevermore.png"
        elif albumNum == 10:
            album = "Midnights"
            description = "Taylor Swift's tenth studio album released in 2022. This album features Lana Del Rey and kickstarted the friendship bracelet trend."
            favTracks = ["- Maroon", "- Mastermind", "- The Great War"]
            albumPicture = "WebDevLab01/Images/TSmidnights.png"
        elif albumNum == 11:
            album = "The Tortured Poets Department"
            description = "Taylor Swift's first double album including The Anthology released in 2024. This is her longest album to date with 31 tracks!"
            favTracks = ["- My Boy Only Breaks His Favorite Toys", "- Guilty as Sin?", "- So High School"]
            albumPicture = "WebDevLab01/Images/TSttpd.png"
        elif albumNum == 12:
            album = "The Life of a Showgirl"
            description = "Taylor Swift's latest album released in 2025! This album features Sabrina Carpenter, released after the conclusion of The Eras Tour"
            favTracks = ["- Opalite", "- Father Figure", "- Ruin The Friendship"]
            albumPicture = "WebDevLab01/Images/TStloas.jpg"


        st.header(f"Your Taylor Swift album is... {album}!")
        st.write(description)
            
        if albumPicture:
                st.image(albumPicture, width=200)
        else:
                st.warning("Album picture not found")
                
        st.subheader(f"Here are some recommended tracks from {album} that you should listen to:")
        for track in favTracks:
                st.write(track)
        
buttonPress()

