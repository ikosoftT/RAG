from src.loader import DocumentLoader

def main():
    print("==Unite testing==\n")

    loaded_data = DocumentLoader("data/", "/home/yikoubaz/Desktop/MyCommonCore/rag-against-the-machine")

    loaded_data.load()



if __name__ == "__main__":
    pass