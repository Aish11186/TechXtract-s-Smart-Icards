import os
import re

print("=== AUDITING ALL MEMBERS AND DESIGN FILES FOR QUOTES ===")

# Map of verified quotes from the PDFs
pdf_quotes = {
    "Aishi": "Vienna waits for you",
    "Akshat Juneja": "To be ballin’, you gotta be all in.",
    "Taanush Kumar": "He who has a why, can bear almost any how.",
    "Ayush Mittal": "Dream big. Stay focused. Let your work speak",
    "Ayush": "Life,although it may only be an accumulation of anguish,is dear to me,and I will defend it.",
    "Rishu Singh": "Fake it till you make it",
    "Yogesh Singh Adhikari": "No expectations, no disappointments.",
    "Yogesh": "No expectations, no disappointments.",
    "Khushi Tyagi": "Claude said it’ll work",
    "Devesh Kumar": "Do not spoil what you have by desiring what you have not; remember that what you now have was once among the things you only hoped for.",
    "Rohan Sharma": "Never allow others to influence to ur decisions!! Beoz at the end, It’s not them who face the Consequences.",
    "Priyanshu Sharma": "A drowning man does not know its vastness, only its depth",
    "Aarush Chugh": "You can sit with a hundred scientists, but life’s experiments will still make a fool out of you before they make you wise.",
    "Aman": "Knowledge is knowing the path; wisdom is questioning it.",
    "Aditya Singh Chauhan": "Never giving up is my magic ~Asta, Black Clover",
    "Prachi Saluja": "Simplicity speaks.",
    "Krish Bora": "Knowledge grows when curiosity refuses to settle.",
    "Bhumik Chhatwal": "Don't follow paths.Build what comes next.",
    "Yatin": "Keep Moving Forward",
    "Amar Gupta": "Carpe Diem",
    "Soumil Kakar": "This intelligence isn’t artificial",
    "Parth Gupta": "Wake up to reality! Nothing ever goes to plan in this accursed world",
    "Aryan Bansal": "The goal is not to be better than everyone. It's to become someone I once thought was impossible.",
    "Ritturaj Singh Thakur": "Chill",
    "Krishna": "ME GODDD",
    "Soumyajit Roy": "Sometimes in order to face storm, you have to become storm yourself.",
    "Abhay Jha": "Show up, figure it out, keep moving.",
    "Shivansh Baweja": "Hardwork works!",
    "Kanha Gupta": "Never give up!",
    "Rudransh Garg": "Silent moves, loud results !!",
    "Ansh Kinra": "Build.Learn.Grow.",
    "Madhav Vats": "It does not matter how slowly you go as long as you do not stop",
    "Tanishk Lakhina": "Building skills, creating solutions, and evolving with every challenge",
    "Tanvi Nagar": "everything you lose is a step you take",
    "Agam Pandey": "Growth begins when you stop allowing negativity to define you.",
    "Shobhit Jauhari": "The expert in anything was once a beginner.",
    "Anshi Jindal": "Dream big, ace bigger.",
    "Shaurya Khati": "Only play games which you can win",
    "Aditya Pathak": "Stay hungry, stay foolish.",
    "Kriti Gautam": "There is nothing stronger than a soft soul in a harsh world.",
    "Dhriti": "Be a player or be played.",
    "Kushagra Chhabra": "Sometimes some breadth are so deep, even heaven can’t hold them",
    "Rudra Pratap": "Keep it simple, make it count.",
    "Yogesh Bhatt": "The only way to do great work is to love what you do.",
    "Shaurya Singh": "पीर फकीर तो चुप ही रहते है , दुनियादार ही दीनी बातें करते है",
    "Kirti Gupta": "If you cannot do great thing, do small things in great way.",
    "Goyam Jain Garg": "Not a finished story, just a rather interesting one in the making.",
    "Avika Makol": "Not perfect, just real",
    "Gaurisha Bhatia": "what is meant to be will always find its way",
    "Harshita Agarwal": "Accept reality, don't expect perfection.",
    "Ayush Prakash": "Code is like humor. When you have to explain it, it’s bad",
    "Vedansh Sharma": "A disciplined mind is the ultimate technology.",
    "Aadit Parti": "Some stories are not written to be understood, but to be experienced.",
    "Jiya Sharma": "No amount of money ever bought a second of time - Tony Stark",
    "Chaitanya Chhillar": "I came, I saw, I forgot why I came.",
    "Dev Raj": "The person who tries to do everything accomplishes nothing",
    "Ishaan Gupta": "अंगेन गात्रं नयनेन वक्त्रं, न्यायेन राज्यं लवणेन भोज्यम",
    "Ishaan": "अंगेन गात्रं नयनेन वक्त्रं, न्यायेन राज्यं लवणेन भोज्यम",
    "Santdaya": "As long as there is life, there is hope.",
    "Yash Bajaj": "walk like a king, or walk like you don't care who the king is",
    "Aditya Singh": "Everything is a win if the goal is to experience 😋",
    "Shrut Jain": "hussing around, while they’re out partying btw...",
    "Pranay Priyansh Choudhary": "Some chapters make sense only in hindsight",
    "Nilesh Sharma": "Chaos is a ladder.",
    "Sara Jain": "im the reason there’s a rule against whatever i just did",
    "Vikas Malhotra": "Be the glitch you want to see in the MATRIX",
    "Yash Beniwal": "Live as if you were to die tomorrow. Learn as if you were to live forever.",
    "Arpit": "Cause it's a bitter sweet symphony",
    "Arpit Tiwari": "Cause it's a bitter sweet symphony",
    "Shoham Goyal": "Do what you can,with what you have ,where you are .",
    "Sarthak Gupta": "Be the reason someone believes in the goodness of people.",
    "Jiya Kumari": "Be the real you and be cheerful.",
    "Aryan Jain": "In dark times, should the stars go out too?",
    "Divyanshu": "Observe. Strategize. Dominate.",
    "Vansh Malhotra": "Dream big, start small, build something extraordinary.",
    "Aman Suhag": "Solitude is where I create.",
    "Anjali Jha": "The only way to do great work is to love what you do.",
    "Ashish": "A little lost, a little becoming."
}

def clean_txt(t):
    return re.sub(r'[\s\W_]+', '', t.lower())

print("Checking Members folder against pdf_quotes...")
for mf in sorted(os.listdir("Members")):
    if not mf.endswith(".html"):
        continue
    p = os.path.join("Members", mf)
    with open(p, "r", encoding="utf-8") as f:
        c = f.read()
    
    nm = re.search(r'<h1 class="member-name">(.*?)</h1>', c)
    name = nm.group(1).strip() if nm else mf
    
    qm = re.search(r'<p class="quote-text">(.*?)</p>', c)
    curr_q = qm.group(1).strip() if qm else "NO QUOTE"
    
    # Check if this person is in pdf_quotes
    matched_key = None
    for k in pdf_quotes:
        if clean_txt(k) == clean_txt(name):
            matched_key = k
            break
        # also match filename
        if clean_txt(k) in clean_txt(mf):
            matched_key = k
            break
            
    if matched_key:
        expected = pdf_quotes[matched_key]
        clean_curr = re.sub(r'&[a-z]+;|[“"”\']', '', curr_q).strip()
        clean_exp = re.sub(r'&[a-z]+;|[“"”\']', '', expected).strip()
        if clean_curr != clean_exp:
            print(f"[MISMATCH Members] {mf} ({name}):")
            print(f"  Current : {curr_q}")
            print(f"  Expected: {expected}")

print("\nChecking Design folder against pdf_quotes...")
for df in sorted(os.listdir("Design")):
    if not df.endswith(".html"):
        continue
    p = os.path.join("Design", df)
    with open(p, "r", encoding="utf-8") as f:
        c = f.read()
    
    nm = re.search(r'<h1 class="member-name">(.*?)</h1>', c)
    if not nm:
        nm = re.search(r'<h1[^>]*>(.*?)</h1>', c)
    name = nm.group(1).strip() if nm else df
    
    qm = re.search(r'<p class="quote-text">(.*?)</p>', c)
    if not qm:
        qm = re.search(r'<p class="quote">(.*?)</p>', c)
    curr_q = qm.group(1).strip() if qm else "NO QUOTE"
    
    matched_key = None
    for k in pdf_quotes:
        if clean_txt(k) == clean_txt(name):
            matched_key = k
            break
        if clean_txt(k) in clean_txt(df):
            matched_key = k
            break
            
    if matched_key:
        expected = pdf_quotes[matched_key]
        clean_curr = re.sub(r'&[a-z]+;|[“"”\']', '', curr_q).strip()
        clean_exp = re.sub(r'&[a-z]+;|[“"”\']', '', expected).strip()
        if clean_curr != clean_exp:
            print(f"[MISMATCH Design] {df} ({name}):")
            print(f"  Current : {curr_q}")
            print(f"  Expected: {expected}")
