
import PyPDF2

# Create a PDF reader object from our merged file.
pdf_reader = PyPDF2.PdfReader('merged_report.pdf')

# Define the start and end pages you want to extract.
# Remember that page indexes start at 0.
# For pages 1-2, we need to use indices 0 and 1.
start_page = 0
end_page = 2 # This is exclusive, so it will stop before page 3 (index 2).

# Create a PDF writer object for our new file.
pdf_writer_part1 = PyPDF2.PdfWriter()

# Loop through the pages in the specified range and add them.
for page_number in range(start_page, end_page):
    pdf_writer_part1.add_page(pdf_reader.pages[page_number])

# Write the new, two-page PDF to a file.
with open('part_1_report.pdf', 'wb') as output_file:
    pdf_writer_part1.write(output_file)

print("Part 1 of the PDF (pages 1-2) extracted successfully!")
print("A new file named 'part_1_report.pdf' has been created.")