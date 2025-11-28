# Trelify (AutoTrello)

**Trelify** is an open-source tool designed to convert your local files and project structures into Trello boards automatically. It leverages the power of Python and Flask to provide a simple web interface for managing your project roadmaps and tasks.

## Features

- **File Ingestion**: Upload text files or documents to parse content.
- **Automated Board Creation**: Automatically creates Trello boards, lists, and cards based on your file content.
- **Web Interface**: A clean, responsive dashboard built with Flask and TailwindCSS.
- **Extensible**: Designed to support multiple file formats and ingestion strategies.

## Getting Started

### Prerequisites

- Python 3.8+
- A Trello Account (API Key & Token)

### Installation

1.  Clone the repository:
    ```bash
    git clone https://github.com/AndreSaul16/Trelify.git
    cd Trelify
    ```

2.  Install dependencies:
    ```bash
    pip install -r requirements.txt
    ```

3.  Set up environment variables:
    Copy `.env.example` to `.env` and fill in your credentials (optional for local dev if entering manually in UI, but recommended).
    ```bash
    cp .env.example .env
    ```

### Usage

1.  Run the application:
    ```bash
    python main.py
    ```

2.  Open your browser and navigate to `http://127.0.0.1:5000`.

3.  Login and start creating boards!

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## License

This project is open source and available under the [MIT License](LICENSE).
