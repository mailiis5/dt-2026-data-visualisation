#all of this extra code was required due to an error 
#I kept having every time I ran the code, it didn't recognize 
#wordcloud as a module, so I had to do this to get it to work.
python -m pip install jupytext
jupytext --to ipynb notebooks/DigitalHumanities/Homework/HomeworkWeek11.py
git add notebooks/DigitalHumanities/Homework/HomeworkWeek11.ipynb
git commit -m "Add Homework Week 11 notebook"
git push
try:
    from wordcloud import WordCloud # type: ignore
except ImportError:
    WordCloud = None
if WordCloud is None:
    raise ImportError("The optional dependency 'wordcloud' is not installed. Install it with: pip install wordcloud")
import urllib.request
#Basically, if the module is not installed, it will raise an error and
#tell you to install it.


#request the text from url and make it readable for python. Also had to
#use "raw.github...." because otherwise it would have just given me html
#code, not the actual text in the file.
text = urllib.request.urlopen(
    "https://raw.githubusercontent.com/itsfoss/text-script-files/master/agatha_complete.txt"
).read().decode("utf-8")
text[:100] #splits the text to only the first 100 characters.

#settings to customize how the word cloud looks
wc = WordCloud(
    background_color="black",   #sets the background color
    max_words=200,              #limits amount of words
    width=800,                  #aspect ratio horizontal
    height=400,                 #aspect ratio vertical
    colormap="viridis",         #color scheme
) .generate(text)               #generates word cloud from the set variable (text)


img = wc.to_image()             #image object is created from the word cloud
img.show()                      #image is displayed in a new window
WordCloud().generate_from_text(text).to_image()
#generates the text from the text variable and converts it to an image
#with the specified settings 



