import tkinter as tk
from tkinter import messagebox,font
from tkinter import *
import mysql.connector as s


mc=s.connect(host='localhost',user='root',passwd='bhoomi',database='loginpage')
if mc.is_connected()==False:
    print('error')
cr=mc.cursor()
sql="CREATE TABLE IF NOT EXISTS users (username varchar(30) PRIMARY KEY,password char(10) not null)"
sql1="create table if not exists report (dreamtype varchar(50) primary key, count int not null)"
cr.execute(sql)
cr.execute(sql1)
mc.commit()


# Create a tkinter window for the login page
login_window = tk.Tk()
login_window.title("Login Page")
login_window.configure(bg="navajo white")

# Create tkinter variables to store user input
username_var = tk.StringVar()
password_var = tk.StringVar()


def signin():
    entered_username = username_var.get()
    entered_password = password_var.get()
    sql="insert into users values('{}','{}')".format(entered_username,entered_password)
    cr.execute(sql)
    mc.commit()
    login_window.destroy()
    open_home_screen(entered_username)
        
            
def login():
    entered_username = username_var.get()
    entered_password = password_var.get()
    
    cr.execute('SELECT * FROM users;')
    data = cr.fetchall()
    flag=False
    for i in data:
        if i[0]==entered_username and i[1]==entered_password:
            login_window.destroy()
            open_home_screen(entered_username)
            
            flag=True
            
    if flag==False:
        messagebox.showinfo("Invalid",'Invalid username or password entered create a new account')
        sign_in_button = tk.Button(login_window, text="Press this button to sign in", command=signin)
        sign_in_button.pack()
        

def open_home_screen(username):
    root = tk.Tk()
    root.title("Dream Interpreter")

    fontObj = tk.font.Font(size=8)
    dream_interpretations = {

 'dog': 'Loyalty and protection',
 'cat': 'Independence and mystery',
 'snake': 'Transformation and healing',
 'elephant': 'Strength and wisdom',
 'bird': 'Freedom and spirituality',

 'airplane': 'Achieving goals and ambition',
 'superhero': 'Feeling empowered and confident',
 'floating': 'Relaxation and peace',

 'river': 'Emotional flow and change',
 'ocean': 'Unconscious mind and vastness',
 'rain': 'Cleansing and renewal',
 'swimming': 'Emotional exploration',

 'falling': 'falling dreams are a sign that something in your life isnt going well It might suggest that you need to rethink a choice for instance or consider a new direction in some areaof your life',
 'losing teeth':' It might mean that you are worried about your attractiveness or appearance for instance It may also indicate that you are concerned about your ability to communicate',
 'dying':'Those people who are approaching the end of life and loved ones around them experience significant and meaningful dreams often relating to a comforting presence preparing to go watching or engaging with the deceased loved ones waiting distressing experiences and unfinished business',
 'test':' To dream of failing an exam being late for one or being unprepared shows that you feel unprepared for the challenges of waking life taking an exam in your dream might reveal an underlying fear of failure',
 'chasing': 'You might be hiding from your own anger passions and other feelings',

 'water':'it means you feel overwhelmed or unsupported by your loved ones',
 'vehicle':'This type of dream should be paid more attention to as it symbolises emotional stress or a bad mental state',
 'car crash':'it can actually mean that you are worried about losing something like a job or even your house',
 'being trapped somewhere':'To dream about being trapped tends to mean you are just worried about your current situation',
 'being unprepared':'Feeling unprepared in a dream may indicate concerns about readiness or self doubt',
 'being trapped': 'A dream of being trapped can suggest a sense of being stuck in a situation or relationship',
 'meeting a celebrity':'Seeing a famous person in a dream may represent your desire for recognition success or a need to incorporate qualities associated with that celebrity',
 'being in an unfamiliar place':'Dreaming of unfamiliar locations may symbolize a desire for new experiences fear of the unknown or a need for change',

 'failing a math test or exam':'This dream may signify feelings of inadequacy or fear of failure in a particular aspect of your life',
 'solving a complex math problem':'solving a challenging math problem can indicate a sense of accomplishment problem solving skills or a desire to overcome difficulties in your waking life',
 'counting numbers':'Counting numbers in a dream may symbolize a need for organization attention to detail or a desire to control certain aspects of your life',
 'mathematical symbols and equations':'it suggest a need to find balance and order in your life or to address a complex issue that requires careful analysis',
 'being in a classroom or lecture':'it might reflect a desire for learning self improvement or a sense of being evaluated or judged by others',
 'teaching math':'it teaching mathematics may symbolize a desire to share your knowledge or experiences with others or a need to feel in control of a situation',
 'infinite numbers or geometric shapes':'it could be associated with a sense of boundless potential a desire for exploration or a feeling of being lost in an infinite world of possibilities',
 'losing track of numbers':'it might reflect concerns about making mistakes overlooking details or feeling disorganized',

 'dreaming of a therapist or psychologist':'it symbolize a desire for self reflection personal growth or a need for guidance to overcome challenges in your waking life',
 'losing your mind':'it might indicate feelings of stress overwhelm or fear of losing control',
 'repressed memories':'it suggest a need to confront unresolved issues or emotions from the past',
 'talking to your subconscious':'it can represent a desire to better understand your inner self your motivations or your hidden desires',
 'facing phobias or anxieties':'They may also indicate a desire to overcome or address these issues',
 'dreams within dreams':'it suggest that you are exploring your own psyche or experiencing a sense of depth and complexity in your thoughts and emotions',
 'psychiatric hospital or therapy session':'it may reflect a need for emotional support healing or a desire to work through mental health issues',
 'jungian archetypes':' may indicate a desire for selfdiscovery and personal growth',
 'regression to childhood':'it symbolize a longing for innocence, comfort, or a need to address unresolved childhood issues',
 'dream analysis':'it can indicate a growing interest in understanding your psyche or personal growth',

 'scientific discoveries':'it can symbolize a desire for knowledge, innovation, or a need to explore new ideas and concepts in your waking life',
 'laboratory experiments':'it represent your analytical thinking, a desire to solve problems, or a need for order and precision',
 'astronomical phenomena':'it can indicate a sense of wonder, fascination with the universe, or a longing for cosmic insights',
 'quantum physics or complex equations':'reflects a desire to understand the intricacies of life or a need to find solutions to challenging problems',
 'inventions and technology':'it suggest a desire for progress, innovation, or a need to adapt to a changing world',
 'nature and biology':'it may symbolize a connection to the natural world, an interest in ecology, or a desire to nurture and grow',
 'time travel or alternate realities':'it can indicate a fascination with the concept of time, choices, and the consequences of your actions',
 'science education or teaching':'it may reflect a desire to share your knowledge, mentor others, or promote learning',
 'medical or health-related dreams':'it may symbolise your concerns about your own health or the health of loved ones',
 'scientific breakthroughs':'it can symbolize your problem-solving skills, inventiveness, or a need for recognition in your field',

 'beautiful landscapes':'it can symbolize a sense of tranquility, adventure, or a need for escape from the demands of daily life',
 'animals in nature':'it may signify a desire for a closer connection with the animal kingdom, or different aspects of your own personality and instincts',
 'gardens and flowers':'it may symbolize personal growth, creativity, or a need to nurture and care for yourself and others',
 'wildlife encounters':'Dreams of interacting with wild animals may signify a need to address primal instincts or confront untamed emotions',
 'sunsets or sunrises':'it can symbolize transitions, the passage of time, or a sense of hope and new beginnings',
 'seasons':'Dreams that involve different seasons may relate to cycles in your life.For example,spring can represent renewal,while winter can signify introspection',
 'natural disasters':'it may reflect feelings of chaos, insecurity, or a fear of losing control in your waking life',
 'camping or outdoor activities':'Dreams of outdoor adventures can indicate a desire for exploration, self-discovery, or a need to reconnect with nature',
 'earth,fire,air':'it can symbolize the fundamental forces of nature and may relate to the balance of these elements within yourself',

 'being late':'Dreaming of being late may indicate a fear of missing opportunities or a sense of urgency about a particular aspect of your life',
 'clocks or watches':'it can symbolize the passage of time and may relate to concerns about deadlines, aging, or the need to manage time more effectively',
 'timepieces stopped or broken':'Dreaming of broken or stopped clocks can suggest a feeling of time standing still or a desire to escape the constraints of time',
 'repeating moments':'Dreams of experiencing a moment over and over can reflect unresolved issues or a need to learn from past experiences',
 'aging or youth':'it may symbolize concerns about the aging process, nostalgia for youth, or a desire to recapture your youth',
 'future events':'Dreams about future events, whether positive or negative, may indicate a sense of anticipation, anxiety, or a need to prepare for what lies ahead',
 'time loops':'Dreams involving time loops, where events repeat in a cyclical manner, can signify a feeling of being stuck in a repetitive pattern in your life',
 'time running out':'Dreaming of time running out may represent a fear of missed opportunities, unresolved issues, or a sense of mortality',
 'freezing or slowing down time':'it can suggest a desire to savor the present moment or a longing to escape from the pressures of a fast-paced life',

 'road trips':'Dreams of embarking on road trips may indicate a sense of adventure, a desire for new experiences, or a need to take a journey of self-discovery',
 'getting lost':'Dreaming of being lost during travel can signify feelings of confusion or a fear of losing direction in your life',
 'packing and unpacking':'it may relate to your readiness or preparation for a new phase in life, or it can signify a need to let go of emotional baggage',
 'missed transportation':'it can suggest concerns about missed opportunities, deadlines, or a fear of not keeping up with the pace of life',
 'exotic destinations':'it can signify a yearning for adventure, a desire to broaden your horizons, or an escape from the ordinary',
 'traveling with others':'it may relate to your relationships, social connections, or the need for cooperation and shared experiences',
 'camping or hiking':'it can symbolize your connection to nature, a desire for solitude, or a need to explore your inner self',
 'foreign cultures':'it may indicate an interest in different perspectives, a desire for cultural enrichment, or a need to adapt to new situations',
 'returning home':'it reflect a sense of nostalgia, a longing for your roots, or a desire for safety and comfort',

 'running away':'Dreaming of running away from a person, place, or situation may indicate a desire to escape or avoid confronting a problem or responsibility',
 'hiding':'Dreams of hiding or seeking shelter can symbolize a need for protection, privacy, or a desire to shield yourself from others',
 'fantasy worlds':'Dreaming of being in a fantastical or imaginary world can signify a longing for a more exciting, magical, or carefree existence',
 'adventure or exploration':'Dreams of adventurous escapades may represent a desire for change, novelty, or a need to break away from routine',
 'recurring escapes':'Repeated dreams of escaping may suggest unresolved issues or ongoing stressors in your life that you are trying to avoid',
 'living in a different era':'it can indicate a desire to escape the complexities of the modern world or a fascination with the past',
 'being a different person':'Dreaming of being someone else can signify a need to temporarily escape your own identity, responsibilities, or challenges',

}
    def interpret_dream():
        dream_text = dream_entry.get().lower()
        interpretation = "Dream interpretation not found for this symbol."
    
        for symbol, meaning in dream_interpretations.items():
            if symbol in dream_text:
                interpretation = meaning
                break

        messagebox.showinfo("Dream Interpretation", interpretation)

    def d_type():
        def dreams():
            if var1.get() == 1:
                result_label.config(text="Lucid dream!")
                
            elif var2.get() == 1:
                result_label.config(text="You were day dreaming!")
               
            elif var3.get() == 1:
                result_label.config(text="It is a Recurring dream!")
               
            elif var4.get() == 1:
                result_label.config(text="It is a false awakening dream!")
                
            elif var5.get() == 1:
                result_label.config(text="It is a healing dream!")
                
            elif var6.get() == 1:
                result_label.config(text="It is a prophetic dream")
                
            else:
                result_label.config(text="Choose an option")
            
    # Create IntVar variables to track checkbox states
        var1 = tk.IntVar()
        var2 = tk.IntVar()
        var3 = tk.IntVar()
        var4 = tk.IntVar()
        var5 = tk.IntVar()
        var6 = tk.IntVar()

    # Create checkboxes
        checkbox1 = tk.Checkbutton(root, text="Are you aware that u were dreaming when u were asleep?", variable=var1)
        checkbox2 = tk.Checkbutton(root, text="Were u awake during your dream?                                   ", variable=var2)
        checkbox3 = tk.Checkbutton(root, text="Were you experiencing the same dream more than once ? ", variable=var3)
        checkbox4 = tk.Checkbutton(root, text="Were you having a dream like waking up but actually not?", variable=var4)
        checkbox5 = tk.Checkbutton(root, text="Were you feeling joyfull about your dream?                        ", variable=var5)
        checkbox6 = tk.Checkbutton(root, text="Were u experiencing the dream that you had in real?       ", variable=var6)

    # Create a button to trigger the nested if loop
        execute_button = tk.Button(root, text="dream type", command=dreams)

    # Create a label to display the result
        result_label = tk.Label(root, text="Result will be displayed here.")

    # Pack the widgets into the window
        checkbox1.pack()
        checkbox2.pack()
        checkbox3.pack()
        checkbox4.pack()
        checkbox5.pack()
        checkbox6.pack()
        execute_button.pack()
        result_label.pack()

    dream_label = tk.Label(root, text="WELCOME TO DREAM INTERPRETER!\nEnter your dream:",font=("Arial", 15) ,width=50,height=5)
    dream_label.pack(padx=50,pady=10)

    dream_entry = tk.Entry(root,width=100)
    dream_entry.pack()
    
    dream_entry.insert(tk.END, "Enter your dream here...")
    dream_entry.pack(padx=60,pady=60)


    interpret_button = tk.Button(root, text="Interpret Dream", command=interpret_dream,width=20,height=2)
    interpret_button.pack()

    #button for executing d_type
    dream_button=tk.Button(root,text="Do you want to know the type of your dream?",command=d_type)
    dream_button.pack(padx=50,pady=50)


    def generate_dream_report():
        report_window = tk.Tk()
        report_window.title("Dream Report")
        report_window.state('zoomed')

        # Function to gather dream type information
        def gather_dream_report():
            dream_report = []# To store the types of dreams selected
            sql="select count from report;"
            cr.execute(sql)
            data=cr.fetchall()
            t1,t2,t3,t4,t5,t6=data
            t=t1+t2+t3+t4+t5+t6
            c1,c2,c3,c4,c5,c6=t
            
            
                
            while True:
                if var1.get():
                    dream_report.append("Day dream")
                if var2.get():
                    dream_report.append("False awakening dream")
                if var3.get():
                    dream_report.append("Healing dream")
                if var4.get():
                    dream_report.append("Lucid dream")
                if var5.get():
                    dream_report.append("Prophetic dream")
                if var6.get():
                    dream_report.append("Recurring dream")
                if not dream_report:
                    report_label.config(text="Please select at least one dream type.")
                else:
                    # Save the dream report to the database or display it as needed
                    dream_report_text = ", ".join(dream_report)
                    c1+=dream_report.count('Lucid dream')
                    c2+=dream_report.count('Daydream')
                    c3+=dream_report.count('Recurring dream')
                    c4+=dream_report.count('False awakening dream')
                    c5+=dream_report.count('Healing dream')
                    c6+=dream_report.count('Prophetic dream')
                    sql1="update report set count={} where dreamtype='lucid dream';".format(c1)
                    sql2="update report set count={} where dreamtype='daydream';".format(c2)
                    sql3="update report set count={} where dreamtype='recurring dream';".format(c3)
                    sql4="update report set count={} where dreamtype='false awakening dream';".format(c4)
                    sql5="update report set count={} where dreamtype='healing dream';".format(c5)
                    sql6="update report set count={} where dreamtype='prophetic dream';".format(c6)
                    cr.execute(sql1)
                    cr.execute(sql2)
                    cr.execute(sql3)
                    cr.execute(sql4)
                    cr.execute(sql5)
                    cr.execute(sql6)
                    mc.commit()

                    def create_pie_chart(canvas, data, colors):
                        total = sum(data)
                        start_angle = 0

                        for item, color in zip(data, colors):
                            angle = (item / total) * 360
                            canvas.create_arc(10, 10, 190, 190, start=start_angle, extent=angle, style=tk.PIESLICE, fill=color)
                            start_angle += angle

                    def show_pie_chart_message():
                        pie_data = [c1,c2,c3,c4,c5,c6]
                        pie_colors = ['red', 'blue', 'green', 'orange', 'purple', 'pink']

                        pie_chart_window = tk.Toplevel(report_window)
                        pie_chart_window.title("Pie Chart")

                        canvas = tk.Canvas(pie_chart_window, width=200, height=200)
                        canvas.pack()

                        create_pie_chart(canvas, pie_data, pie_colors)


                    # Create a button to display the pie chart in a message box
                try:
                    show_pie_chart_button = tk.Button(report_window, text="Show Pie Chart", command=show_pie_chart_message)
                    show_pie_chart_button.pack()
                except TclError:
                    break
                    

                report_window.mainloop()
                                   


        # Create IntVar variables to track checkbox states
        var1 = tk.IntVar()
        var2 = tk.IntVar()
        var3 = tk.IntVar()
        var4 = tk.IntVar()
        var5 = tk.IntVar()
        var6 = tk.IntVar()

        # Create checkboxes for dream types
        checkbox1 = tk.Checkbutton(report_window, text="Day dream               ", variable=var1)
        checkbox2 = tk.Checkbutton(report_window, text="False awakening       ", variable=var2)
        checkbox3 = tk.Checkbutton(report_window, text="Healing dream         ", variable=var3)
        checkbox4 = tk.Checkbutton(report_window, text="Lucid dream             ", variable=var4)
        checkbox5 = tk.Checkbutton(report_window, text="Prophetic dream      ", variable=var5)
        checkbox6 = tk.Checkbutton(report_window, text="Recurring dream      ", variable=var6)

        # Create a button to trigger dream report generation
        generate_button = tk.Button(report_window, text="Generate Dream Report", command=gather_dream_report)

        # Create a label to display the result
        report_label = tk.Label(report_window, text="")
        
        # Pack the widgets into the report window
        checkbox1.pack()
        checkbox2.pack()
        checkbox3.pack()
        checkbox4.pack()
        checkbox5.pack()
        checkbox6.pack()
        generate_button.pack(padx=50,pady=30)
        report_label.pack()

        report_window.mainloop()
    def reswin():
        root.destroy()
        generate_dream_report()
    resultg_button=tk.Button(root,text="to get the report\npress this button",command=reswin)
    resultg_button.pack()


    root.configure(bg="pale violet red")
    root.state('zoomed')

username_label = tk.Label(login_window, text="Username:")
username_label.pack()
username_entry = tk.Entry(login_window, textvariable=username_var)
username_entry.pack()

password_label = tk.Label(login_window, text="Password:")
password_label.pack()
password_entry = tk.Entry(login_window, textvariable=password_var, show="*")
password_entry.pack()

login_button = tk.Button(login_window, text="Login", command=login)
login_button.pack()

##signin_label=tk.Label(login_window, text="")
##signin_label.pack()


# Start the tkinter main loop
login_window.state('zoomed')
login_window.mainloop()
