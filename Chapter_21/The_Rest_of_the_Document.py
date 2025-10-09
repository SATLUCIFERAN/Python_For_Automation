
#The Great Splitter.
import PyPDF2

# Create a PDF reader object from our merged file.
pdf_reader = PyPDF2.PdfReader('merged_report.pdf')
start_page = 0
end_page = 2 
pdf_writer_part1 = PyPDF2.PdfWriter()
for page_number in range(start_page, end_page):
    pdf_writer_part1.add_page(pdf_reader.pages[page_number])

with open('part_1_report.pdf', 'wb') as output_file:
    pdf_writer_part1.write(output_file)

print("Part 1 of the PDF (pages 1-2) extracted successfully!")
print("A new file named 'part_1_report.pdf' has been created.")





#The Rest of the Document.

import PyPDF2

# Re-create a PDF reader object.

pdf_reader = PyPDF2.PdfReader('merged_report.pdf')
pdf_writer_part2 = PyPDF2.PdfWriter()
total_pages = len(pdf_reader.pages)
for page_number in range(end_page, total_pages):
    pdf_writer_part2.add_page(pdf_reader.pages[page_number])


with open('part_2_report.pdf', 'wb') as output_file:
    pdf_writer_part2.write(output_file)

print("Part 2 of the PDF extracted successfully!")
print("A new file named 'part_2_report.pdf' has been created.")