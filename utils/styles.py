def load_css():
    return """
    <style>

    .main-card {
        background-color: #ffffff;
        padding: 20px;
        border-radius: 12px;
        box-shadow: 0px 2px 10px rgba(0,0,0,0.08);
        margin-bottom: 15px;
    }

    .header-gradient {
        background: linear-gradient(90deg, #1e90ff, #6a5acd);
        color: white;
        padding: 15px;
        border-radius: 10px;
        font-weight: bold;
    }

    .success {
        background-color: #e6f9f0;
        border-left: 6px solid #00c853;
        padding: 15px;
        border-radius: 8px;
    }

    .warning {
        background-color: #fff4e5;
        border-left: 6px solid #ff9800;
        padding: 15px;
        border-radius: 8px;
    }

    .error {
        background-color: #fdecea;
        border-left: 6px solid #f44336;
        padding: 15px;
        border-radius: 8px;
    }

    .score-box {
        text-align: center;
        font-size: 40px;
        font-weight: bold;
        color: #f44336;
    }

    .small-box {
        text-align: center;
        padding: 10px;
        border-radius: 10px;
        background: #f5f5f5;
    }

    </style>
    """