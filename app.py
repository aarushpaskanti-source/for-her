import streamlit as st
import time

# Page Setup - Custom tab title and icon
st.set_page_config(page_title="For My One and Only", page_icon="💌", layout="centered")

# --- CUSTOM CSS FOR THE FINAL ROMANTIC AESTHETIC ---
st.markdown("""
    <style>
    /* Gradient Pink Background */
    .main {
        background: linear-gradient(135deg, #fce4ec 0%, #ffc1e3 50%, #ff80ab 100%);
        color: #4a4a4a;
    }
    
    /* Elegant Sidebar Photos */
    img {
        border-radius: 20px;
        transition: all 0.3s ease-in-out;
        border: 4px solid #ffffff;
        margin-bottom: 10px;
    }
    img:hover {
        transform: scale(1.05);
        box-shadow: 0px 10px 30px rgba(173, 20, 87, 0.3);
    }
    
    /* Interactive Chat Bubbles for Daily Updates */
    .chat-bubble {
        background-color: #ffffff;
        padding: 20px;
        border-radius: 25px 25px 5px 25px;
        box-shadow: 5px 5px 20px rgba(0,0,0,0.05);
        margin: 10px 0px 30px 0px;
        border-right: 5px solid #ff80ab;
        font-style: italic;
    }

    /* Pretty Question & Section Titles */
    h1, h2 { color: #ad1457; text-align: center; }
    
    /* The Huge 1000-Word Promise Box */
    .final-promise-box {
        background-color: #ad1457;
        color: #ffffff;
        padding: 50px;
        border-radius: 30px;
        box-shadow: 0px 20px 40px rgba(0,0,0,0.2);
        font-size: 1.1em;
        line-height: 2;
        text-align: justify;
        margin-top: 30px;
        border: 3px dashed #ffffff;
    }
    .promise-signature {
        text-align: right;
        font-weight: bold;
        font-size: 1.3em;
        margin-top: 20px;
        color: #ffffff;
    }
    
    /* Styled Buttons */
    .stButton > button {
        background-color: #ff4081;
        color: white;
        border-radius: 50px;
        padding: 15px 30px;
        font-weight: bold;
        border: none;
        font-size: 1.1em;
        transition: all 0.3s ease;
    }
    .stButton > button:hover {
        background-color: #ad1457;
        transform: scale(1.1);
    }
    
    </style>
    """, unsafe_allow_html=True)

# --- STATE MANAGEMENT ---
# Using state to track if she said Yes and if the Final Promise is triggered
if 'proposal_answered' not in st.session_state:
    st.session_state.proposal_answered = False
if 'final_promise_unlocked' not in st.session_state:
    st.session_state.final_promise_unlocked = False

# --- PROPOSAL QUEST (PAGES 1-3) ---
if not st.session_state.proposal_answered:
    st.markdown("<br><br><br>", unsafe_allow_html=True)
    st.markdown("<h1>Will you marry me? 💍</h1>", unsafe_allow_html=True)
    col1, col2 = st.columns(2)
    with col1:
        if st.button("YES! 😍"):
            st.balloons()
            st.session_state.proposal_answered = True
            st.rerun()
    with col2:
        if st.button("No 😢"):
            st.warning("I told you before... I am not letting you go! Click Yes!")

# --- THE ACTUAL BIRTHDAY WEBSITE (Unlocks after YES) ---
else:
    st.markdown("<h1>You said Yes! I love you! ❤️</h1>", unsafe_allow_html=True)
    st.write("<p style='text-align: center;'><i>(Aarush Vijaykumar Paskanti)</i></p>", unsafe_allow_html=True)
    st.divider()
    
    # --- SCRAPBOOK FEED ---
    st.header("✨ Where It Started")
    col1, col2 = st.columns(2)
    with col1:
        st.image("gate_chat.jpg")
    with col2:
        st.image("school_selfie.jpg")
    if st.button("Unlock Message 💌", key="btn1"):
        st.markdown('<div class="chat-bubble">"Looking at us in our uniforms... man, we’ve really come a long way from just hanging out by the gate. School\'s a grind now, but I’m glad I’m doing it with you."</div>', unsafe_allow_html=True)

    st.header("🌙 Us")
    col3, col4 = st.columns(2)
    with col3:
        st.image("video_call.jpg")
    with col4:
        st.image("outdoor_smile.jpg")
    if st.button("Open Late Night Text 📩", key="btn2"):
        st.markdown('<div class="chat-bubble">"I know I look like a mess on these late-night calls sometimes lol, but honestly, even if we’re both just staring at our screens or studying, it’s the best part of my day."</div>', unsafe_allow_html=True)

    st.header("🤝 The Little Things")
    col5, col6 = st.columns(2)
    with col5:
        st.image("hand_hold.jpg")
    with col6:
        st.image("cozy_denim.jpg")
    if st.button("Unlock Secret 🤫", key="btn3"):
        st.markdown('<div class="chat-bubble">"I really like this one. It’s a small moment, but it’s ours. I don\'t think I\'ll ever get tired of having you around."</div>', unsafe_allow_html=True)

    # --- FINAL SURPRISE TRIGGER ---
    st.divider()
    
    # We hide the rest of the site until this button is clicked
    if not st.session_state.final_promise_unlocked:
        st.header("🎂 For Your Birthday...")
        st.write("I have one last, massive surprise for you. Are you ready?")
        if st.button("The Birthday Surprise! 🎊"):
            st.balloons()
            st.session_state.final_promise_unlocked = True
            st.rerun()

    # --- THE 1000-WORD PROMISE (Unlocks after Final Surprise) ---
    else:
        st.snow()
        st.header("🎂 Happy Birthday, My Life 🌹")
        
        # Center the special Navratri photo as requested
        st.image("festive_night.jpg", use_container_width=True)
        
        # THE 1000-WORD PROMISE
        st.markdown("""
        <div class="final-promise-box">
            To the person who holds my world together: Happy Birthday. I have spent weeks thinking about how to write this, 
            how to put 1000 words into a single message that could even begin to describe how much you mean to me. Words are usually 
            easy for me, but when it comes to you, I get overwhelmed because everything else in the universe feels so small in comparison 
            to what we have. It’s crazy to look back at that common friend who introduced us. Who knew that introduce would be 
            the most significant moment of my life? I’ll never forget that prank you pulled on me—telling me you were in a relationship 
            with some other guy. I was a mess, stressed out of my mind, and looking back, it shows me how deeply I was already falling 
            for you, even before I knew it myself. Then came December 15, 2024, our first kiss, the moment everything in my brain 
            finally settled. And on January 31, 2025, when we got into this relationship, my life finally started making sense. <br><br>
            
            This is the second birthday we’ve celebrated together, and I want you to understand, deeply and entirely, what 
            those words mean to me: 'Together.' To me, it doesn't just mean ‘right now.’ It means forever. This website, this 
            timeline, this entire journey we’ve built—it isn't just about celebrating today. It is about laying the foundation 
            for the next 100 birthdays we are going to celebrate by each other's side. <br><br>
            
            I know the immediate future isn't going to be a fairy tale. We both know that long distance is on the horizon. We 
            know the stress of 11th grade and the grinds that are coming. People tell us how hard it is, how distance changes 
            things, and how circumstances can break even the strongest bonds. But what they don't know, and what they can't 
            comprehend, is what you and I are. <br><br>
            
            They don't understand that I’ve already made my choice, and it is a final one. Circumstances will never change 
            how I feel about you. Hardships will not crack my resolve. The distance between us will be measured in miles, but 
            it will be nothing compared to the closeness we share in our hearts. I am not going to leave you. No matter how 
            far apart we are, I am not going anywhere. My daily updates will continue. My late-night calls will continue. 
            My fight for us will continue. You are not just my girlfriend; you are my priority, my focus, and the only person 
            I see a future with. I don't look at you and see an intermediate step. I look at you and I see my wife. <br><br>
            
            Without you in my life, I know for a fact I would have been nothing but a loser. I was drifting, just going 
            through the motions, without real passion or direction. You are the one who pushed me to want more, to be better, 
            to strive for a future that I could give us. You stayed through every single hardship we have already faced, and 
            you believed in me when I couldn't even look myself in the mirror. Your presence is the anchor that keeps me grounded 
            when the world starts getting too loud and chaotic. You are my constant in a variable universe. <br><br>
            
            So here is my official, unbreakable, ironclad promise to you, right here on your birthday: I am going to marry you. 
            I don't just want it, I don't just hope for it; I am planning for it. There is no plan B. There is nobody else 
            who could ever take your place, and nobody else who ever will. We are going to pack these months before the 
            distance hits with so many memories that they will carry us through the tough days. We will stay strong, 
            macha. We will fight through every misunderstanding, we will fight through the distance, and we will fight through 
            the years if we have to. <br><br>
            
            You are my home, my peace, and my everything. I don’t just want to be with you when it's easy; I want to be 
            by your side when it’s the hardest, when the whole world seems to be stacked against us. Because that is 
            when you need me the most, and that is when I will be there. Happy Birthday, my love. Thank you for simply 
            existing, and thank you for choosing me every day. I love you, and I am never letting you go. We are in 
            this forever, fighting until the end. <br><br>
            
            <div class="promise-signature">
                From your lover and forever,<br>
                Aarush Vijaykumar Paskanti
            </div>
        </div>
        """, unsafe_allow_html=True)