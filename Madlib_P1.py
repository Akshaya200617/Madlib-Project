#When Hearts Cross Paths
class A:
    def __init__(self):
        print("""Meera decides not to get too involved.
            She greets Arjun politely but keeps her distance,putting studies first.
            Arjun seems a bit disappointed but respects her decision.
            Weeks pass, and Meera starts hearing rumors that Arjun is hiding a painful past.
            One day, Arjun helps her in a tough coding project, proving he genuinely cares.""")              
        print("""Choices:
            A) Thank him and offer friendship 🤝
            B) Still avoid him, afraid of distractions 🚪""") 
        choice=input("Enter your choice")
        if(choice== "A" or choice=="a"):
            self.A_1()
        elif(choice== "B" or choice=="b"):
            self.A_2()
        else:
            print("Enter a correct choice")     
    def A_1(self):
        print("""Meera and Arjun slowly become good friends.
            One night, he confesses he had once loved someone who betrayed him, so he fears love.
            Meera feels touched, and over time, their bond blossoms into slow but pure love. ❤️""")
        print("""They both graduate, supporting each other’s dreams, 
            proving sometimes friendship first leads to everlasting love.""")

    def A_2(self):
        print("""Meera walks away, never letting Arjun close. Years later, she sees him successful at a tech company, but with another girl beside him.
            She wonders, “What if I had given him a chance?""")
        print("""Meera never lets him close. Years later, she sees him at a tech conference, smiling with another girl. A pang of regret strikes her heart.
            Sometimes, love stories never begin because we don’t take the first step. 💔""")  
    def __del__(self):
        print("THE END")
        
class B:
    def __init__(self):
        print("""Meera starts sitting with Arjun in lab sessions, sharing jokes and study notes.
            They grow close, and he even walks her home sometimes.
	        Arjun opens up that he left his old college because of a betrayal by someone he loved.
	        Their bond deepens, but suddenly an old friend of Arjun, a girl named Riya, enters their campus.
	        Meera and Arjun grow close. He shares his painful past:           
            his ex cheated on him with his best friend,which made him leave his old college.
            Just as their friendship starts turning into love, Riya, his ex, suddenly joins their campus.""")       
        print("""👉 Choice 2 for Path B: 
            A)Trust Arjun and stay close 💞
            B)Get suspicious of Riya and pull away ⚡""")
        choice=(input("Enter your choice:"))
        if(choice=="A" or choice=="a"):
            self.B_1()
        elif(choice=="B" or choice=="b"):
            self.B_2()
        else:
            print("Enter a correct choice")
    def B_1(self):
        print("""	Meera stands by him, ignoring Riya’s manipulations.
	        Arjun realizes Meera is different — she heals the wounds Riya caused.
	        On graduation day, Arjun proposes under the rain where they first met.
            Meera smiles, saying yes. Their story becomes one of healing, trust, and love. 🌧️❤️""")   
    def B_2(self):
        print("""Meera grows insecure, thinking Arjun still has feelings for Riya.
            Misunderstandings pile up until one day Arjun, heartbroken, leaves without a word.
            Later, Meera discovers Riya was lying all along, but it’s too late.
            Tears flow, but it’s too late. She lost him to her doubts. 💔""")       
    def __del__(self):
        print("THE END")      
class C:
    def __init__(self):
        print("""Meera feels uneasy around Arjun. She avoids him whenever possible.
            One night, she notices Arjun talking secretly on the phone, looking stressed.
            Later, she discovers he’s connected to something mysterious — possibly cyber hacking! 💻
            Arjun confronts her, saying he isn’t what he seems, but he can’t explain yet.
            Meera avoids Arjun, sensing something off. Then she discovers his connection to cyber hacking.
            hen confronted, Arjun admits he once worked with a hacking group but left after realizing it was wrong.
            Now they’re threatening him.""")
        print("""👉 Choice 2 for Path C:
            A)Confront him directly and demand truth 🔍
            A)Stay away completely, fearing danger 🚫""")
        choice=input("Enter your choice:")
        if(choice=="A" or choice=="a"):
            self.C_1()
        elif(choice=="B" or choice=="b"):
            self.C_2()
        else:
            print("Enter a correct choice")
    def C_1(self):
        print("""Meera helps Arjun expose the hacking group by reporting it anonymously.
            The danger passes, and Arjun is free — but he decides to leave college for a fresh start.
            Before leaving, he thanks Meera for saving him, but their paths diverge.""")
    def C_2(self):
        print("""Meera cuts all ties, never speaking to him again.
            A few months later, news spreads that Arjun was arrested for cyber crimes.
            She feels relieved, yet deep down wonders if she judged too soon.""")
    def __del__(self):
        print("THE END")
def story():
    print("When Hearts Cross Paths")
    she=str(input("Enter Female lead's name:"))
    he=str(input("Enter Male lead's name:"))
    print(f"""A college girl named {she}, focused on her studies and dreams,
        is returning home on a rainy evening. 
        She suddenly bumps into Arjun, a charming but mysterious guy carrying books. 
        Both apologize""")
    print("""Choice 1: How should Meera react to Arjun’s sudden entry into her life?
        A) Stay friendly but focus only on studies 📚 
        B) Get closer and try to know him more 💬   
        C) Keep a distance, something feels strange  """)
    choice=input("Enter your choice:")
    if(choice=="A" or choice=="a"):
        a=A()
    elif(choice=="B" or choice=="b"):
        b=B()
    elif(choice=="C" or choice=="c"):
        c=C()
    else:
        print("Enter a correct choice!!!") 
story()
