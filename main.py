import pyttsx3  #não sei o que faz
import PyPDF2  #não sei o que faz
from tkinter.filedialog import *  #não sei o que faz
 
book = askopenfilename()
pdfreader = PyPDF2.PdfReader(book)
pages = len(pdfreader.pages)

for num in range(0,pages):
    page = pdfreader.pages[num]
    text = page.extract_text()
    player = pyttsx3.init()#te
    player.say(text)
    player.runAndWait()
