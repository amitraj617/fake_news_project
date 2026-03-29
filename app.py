from flask import Flask, request, render_template_string
from model import predict
from newsapi import NewsApiClient

app = Flask(__name__)

newsapi = NewsApiClient(api_key="3dbf628b988a455aa9fef4142a93006d")

HTML = """
<h1>Fake News Detection System</h1>

<form method="POST">

<textarea name="news" rows="6" cols="60" placeholder="Paste news text"></textarea><br><br>

<button type="submit">Analyze</button>

</form>

{% if result %}

<h2>Prediction: {{result}}</h2>

<p>Fake Probability: {{fake}}</p>
<p>Real Probability: {{real}}</p>

<h3>Related News Articles</h3>

<ul>

{% for link in links %}

<li><a href="{{link.url}}" target="_blank">{{link.title}}</a></li>

{% endfor %}

</ul>

{% endif %}
"""

@app.route("/", methods=["GET","POST"])

def home():

    result=None
    fake=None
    real=None
    links=[]

    if request.method=="POST":

        text=request.form["news"]

        result,fake,real=predict(text)

        articles=newsapi.get_everything(q=text, language="en", page_size=5)

        links=articles["articles"]

    return render_template_string(HTML,
                                  result=result,
                                  fake=fake,
                                  real=real,
                                  links=links)

if __name__=="__main__":
    app.run(debug=True)
