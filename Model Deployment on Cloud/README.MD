#  How to Deploy Your Flask Sentiment Analysis Project on PythonAnywhere  

---

## Step 1: Create and prepare your project folder  

On your computer, create a new folder called:  

**English Sentiment Analysis**  

Inside this folder, include:  

```
Model Training and Testing/
    ├── tfidf_vectorizer.pkl
    ├── naive_bayes_model.pkl

GUI Development/
    ├── app.py
    ├──templates/
        └── index.html
```

Once everything is ready, zip the folder:  

- **Windows:** Right-click → *Send to → Compressed (zipped) folder*  
- **Mac:** Right-click → *Compress “English Sentiment Analysis”*  

You’ll now have:  

**English Sentiment Analysis.zip**

---

## Step 2: Login to PythonAnywhere  

1. Go to [pythonanywhere.com](https://www.pythonanywhere.com).  
2. If you don’t have an account, create one.  
3. You’ll receive a verification email — open it and verify your account.  
4. After verification, you’ll be redirected to your dashboard.  

---

## Step 3: Upload your zip file  

1. On the dashboard, click on **Files** (on the right-hand side).  
2. Under “Upload a file,” upload your **English Sentiment Analysis.zip** file.  

---

## Step 4: Open Bash console and unzip  

1. Click on the **Consoles** tab.  
2. Start a **new Bash console**.  
3. Run the following command to unzip your uploaded file:  

```
unzip English\ Sentiment\ Analysis.zip
```

(The backslashes are needed because there are spaces in the folder name, you can also type in inverted commas.)  

Once done, you’ll now see your unzipped folder inside your directory:  

```
/home/yourusername/English Sentiment Analysis
```

---

## Step 5: Set up your web app  

1. Go to the **Web** tab.  
2. Click **Add a new web app**.  
3. Choose **Manual configuration**.  
4. Select **Python 3.10** (or whichever version matches your environment).  

After setup, scroll down to find two important fields:  

- **Source code directory**  
- **WSGI configuration file**  

In **Working directory**, enter your folder path, for example:  

```
/home/airejtashfeen1505/English Sentiment Analysis
```

*(Replace “airejtashfeen1505” with your own username.)*  

This is where your Python Anywhere finds the code

Then click the link next to **WSGI configuration file**, e.g.:  

```
/var/www/airejtashfeen1505_pythonanywhere_com_wsgi.py
```

It will open the WSGI file in the PythonAnywhere editor.  

---

## Step 6: Replace the WSGI file contents completely  

Delete everything currently inside the file and replace it with:  

```python
import sys
import os

path = '/home/airejtashfeen1505/English Sentiment Analysis/GUI Development'
if path not in sys.path:
    sys.path.append(path)

from app import app as application
```

⚠️ *Important:* Replace **airejtashfeen1505** with your own PythonAnywhere username.  

Then **Save** the file.  

---

## Step 7: Adjust your app.py for deployment  

To do this, navigate to the Files tab, navigate to your Project directory i.e. "English Sentiment Analysis" and then under "GUI Development/app.py"

❌ Replace this at the end of the file  

```python
if __name__ == "__main__":
    app.run(debug=True, port=5000)
```

With this

```python
if __name__ == "__main__":
    app.run()
```

These are only for local testing and should not be used in deployment.  

---

## Why there’s a different app.py for local vs deployment  

When you test locally, Flask runs on your computer using:  

```python
app.run(debug=True, port=5000)
```

But when you deploy on PythonAnywhere, it already provides its own server — so if you keep `debug=True` or specify `localhost:5000`, it will conflict and fail to run.  
That’s why for deployment, you remove those extra arguments and just leave:  

```python
    app.run()
```

---

## Step 8: Reload and launch your web app  

1. Go back to the **Web** tab.  
2. Scroll up and click **Reload** (top-right corner).  
3. Open a new browser tab and visit:  

```
yourusername.pythonanywhere.com
```

 Your **English Sentiment Analysis** Flask app is now live on the cloud!
