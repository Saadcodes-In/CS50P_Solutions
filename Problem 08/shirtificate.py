from fpdf import FPDF

def main():
    name = input("Name: ")
    create_shirtificate(name)


def create_shirtificate(name):
    pdf = FPDF(orientation="P", unit="mm", format="A4")
    pdf.add_page()

    # Title at top
    pdf.set_font("Helvetica", "B", 24)
    pdf.cell(0, 40, "CS50 Shirtificate", new_x="LMARGIN", new_y="NEXT", align="C")

    # Add shirt image (assuming "shirtificate.png" is in the same folder)
    pdf.image("shirtificate.png", x=10, y=60, w=190)

    # Write name on top of shirt (white text)
    pdf.set_font("Helvetica", "B", 24)
    pdf.set_text_color(255, 255, 255)
    pdf.text(x=60, y=140, txt=f"{name} took CS50")

    # Save PDF
    pdf.output("shirtificate.pdf")


if __name__ == "__main__":
    main()