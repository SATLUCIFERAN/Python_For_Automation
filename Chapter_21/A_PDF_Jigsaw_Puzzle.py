
import PyPDF2

# A fundamental point: File Paths!
# If your files are in the same folder as your script, you only need the filename.
# If they are in a subfolder, you need to include the folder name (e.g., 'data/report.pdf').
# For this example, let's assume 'part1.pdf' and 'part2.pdf' are in the same folder.
pdf_files = ['part1.pdf', 'part2.pdf']

# Create a PDF merger object.
pdf_merger = PyPDF2.PdfMerger()

# Loop through each PDF file and append it to the merger object.
for filename in pdf_files:
    pdf_merger.append(filename)

# Write the merged PDF to a new file.
with open('merged_report.pdf', 'wb') as merged_file:
    pdf_merger.write(merged_file)

print("PDF files merged successfully!")
print("A new file named 'merged_report.pdf' has been created.")