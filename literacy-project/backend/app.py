from flask import Flask, jsonify
from flask_cors import CORS
import pandas as pd
import random

from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn.preprocessing import LabelEncoder

app = Flask(__name__)
CORS(app)

# Load Dataset
df = pd.read_csv("GOI_updated_with_dummy_data.csv")

literacy_col = "Literacy Rate (Persons) - Total - 2011"

# Create Categories
def create_category(rate):
    if rate < 70:
        return "Low"
    elif rate < 85:
        return "Medium"
    else:
        return "High"

df["Category"] = df[literacy_col].apply(create_category)

# Encode Categories
le = LabelEncoder()
df["Category_Encoded"] = le.fit_transform(df["Category"])

# Train Model
X = df[[literacy_col]]
y = df["Category_Encoded"]

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

model = DecisionTreeClassifier()
model.fit(X_train, y_train)

print("✅ AI Model Trained Successfully")

# Suggestion Database
suggestion_bank = {
    "Low": [
        "Build more government schools",
        "Adult literacy programs",
        "Free education materials",
        "Improve rural schools",
        "Increase female education awareness",
        "Village learning centers",
        "Free transportation for students",
        "Scholarship programs",
        "Digital classrooms",
        "Community teaching initiatives"
    ],

    "Medium": [
        "Promote digital learning",
        "Improve teacher training",
        "Smart classroom implementation",
        "Provide merit scholarships",
        "Enhance STEM education",
        "Expand vocational training",
        "Internet access in schools",
        "Career guidance programs",
        "Coding education",
        "Skill development workshops"
    ],

    "High": [
        "Focus on higher education",
        "Promote AI and coding",
        "Research and innovation centers",
        "Startup incubation programs",
        "Industry-academia collaboration",
        "Global exchange programs",
        "Advanced skill development",
        "Entrepreneurship programs",
        "Technology research hubs",
        "Future-ready workforce initiatives"
    ]
}


@app.route('/literacy/<state_name>', methods=['GET'])
def get_literacy(state_name):

    result = df[
        df["Country/ States/ Union Territories Name"]
        .str.lower() == state_name.lower()
    ]

    if result.empty:
        return jsonify({
            "state": state_name,
            "literacy_rate": 0,
            "predicted_category": "Unknown",
            "suggestions": [],
            "funny_message": "❌ State not found."
        })

    literacy_rate = float(
        result.iloc[0][literacy_col]
    )

    prediction = model.predict([[literacy_rate]])[0]

    category = le.inverse_transform([prediction])[0]

    # Pick 5 random suggestions
    suggestions = random.sample(
        suggestion_bank[category],
        min(5, len(suggestion_bank[category]))
    )

    funny_message = ""

    # Bihar Special Mode 😆
    if state_name.lower() == "bihar":

        funny_messages = [
            "🤣 Bihar says 'I Quit' but Education says 'Not Today!'",
            "📚 Books are lighter than carrying regrets.",
            "🚀 From Bihar to NASA starts with one chapter.",
            "🔥 Literacy Loading... Please Don't Close The Tab.",
            "😂 Education Quest Accepted. 'I Quit' Button Disabled.",
            "🎮 Bihar XP Needed: Read More, Level Up Faster!",
            "🏆 Achievement Locked: Become Smarter Than Yesterday.",
            "😎 Even AI believes Bihar can become a literacy champion.",
            "💡 Reading books increases intelligence by approximately 'a lot'.",
            "🚀 Mission Bihar: Make every student a superhero."
        ]

        funny_message = random.choice(funny_messages)

    else:

        generic_messages = [
            "📚 Knowledge is the most powerful investment.",
            "🚀 Education creates opportunities.",
            "🎯 Every learner matters.",
            "💡 Literacy drives development.",
            "🏆 Learning today, leading tomorrow."
        ]

        funny_message = random.choice(generic_messages)

    return jsonify({
        "state": state_name,
        "literacy_rate": literacy_rate,
        "predicted_category": category,
        "suggestions": suggestions,
        "funny_message": funny_message
    })

@app.route('/states')
def get_states():

    states = sorted(
        df["Country/ States/ Union Territories Name"]
        .dropna()
        .unique()
        .tolist()
    )

    return jsonify(states)

if __name__ == '__main__':
    app.run(debug=True)