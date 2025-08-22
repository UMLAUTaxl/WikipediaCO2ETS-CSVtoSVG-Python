#Goto https://carbonpricingdashboard.worldbank.org/compliance/price
#Scroll down to the graph
#Choose your countries/regions
#Recommended: EU ETS, China national ETS, Germany ETS, Liechtenstein carbon tax, Norway carbon tax, Sweden carbon tax, Switzerland carbon tax, Switzerland ETS, Uruguay CO2 tax and USA(?) or some region of it
#Click on Download > Download CSV and save (as price-trends-for-select.csv)
#Install Python (pip is usually installed with it) and svgwrite: python -m pip install svgwrite
#Run Python with this code: python CSVtoSVG.py
#Look at output.svg
import csv
import svgwrite
import sys

# Read CSV file
with open('price-trends-for-select.csv', 'r') as csvfile:
    reader = csv.reader(csvfile, delimiter=';')
    header = next(reader)
    data = [row for row in reader]

# Create SVG file
dwg = svgwrite.Drawing('output.svg', size=(800, 600))

# Define colours for the lines in the graph
colors = ['#ff0000', '#00ff00', '#0000ff', '#ffff00', '#ff00ff', '#00ffff', '#800000', '#008000', '#000080']

# Draw lines
x_values = [int(row[0]) for row in data]
min_x = min(x_values)
max_x = max(x_values)
scale_x = 650 / (max_x - min_x)
for i, category in enumerate(header[1:]):
    y_values = [float(row[i+1].replace(',', '.')) for row in data]
    max_y = max(y_values)
    min_y = min(y_values)
    scale_y = 450 / (max_y - min_y)
    offset_y = 50
    points = [(100 + (x - min_x) * scale_x, 550 - (y - min_y) * scale_y) for x, y in zip(x_values, y_values)]
    dwg.add(dwg.polyline(points, stroke=colors[i], stroke_width=2, fill='none'))

# Draw axes
dwg.add(dwg.rect(insert=(50, 50), size=(700, 500), fill='none', stroke='black', stroke_width=1))
dwg.add(dwg.line((100, 50), (100, 550), stroke='black', stroke_width=1))  # y-Axis
dwg.add(dwg.text('€/tCO2', insert=(60, 300), font_size=16, transform='rotate(-90, 60, 300)'))  # Caption for y-Axis
for y in range(int(min_y), int(max_y) + 1, 10):
    dwg.add(dwg.line((95, 550 - (y - min_y) * scale_y), (105, 550 - (y - min_y) * scale_y), stroke='black', stroke_width=0.5))
    dwg.add(dwg.text(str(y), insert=(60, 550 - (y - min_y) * scale_y + 5), font_size=10))
    dwg.add(dwg.line((750, 550 - (y - min_y) * scale_y), (755, 550 - (y - min_y) * scale_y), stroke='black', stroke_width=0.5))
dwg.add(dwg.line((100, 550), (750, 550), stroke='black', stroke_width=1))  # x-Axis
dwg.add(dwg.text('Jahr', insert=(400, 570), font_size=16))  # Caption for x-Axis
for x in range(min_x, max_x + 1, 5):
    dwg.add(dwg.line((100 + (x - min_x) * scale_x, 545), (100 + (x - min_x) * scale_x, 555), stroke='black', stroke_width=0.5))
    dwg.add(dwg.text(str(x), insert=(100 + (x - min_x) * scale_x - 10, 580), font_size=10))

# Add legend
legend_x = 100
legend_y = 50
dwg.add(dwg.rect(insert=(legend_x, legend_y), size=(150, 200), fill='white', stroke='black', stroke_width=1))
for i, category in enumerate(header[1:]):
    dwg.add(dwg.rect(insert=(legend_x + 10, legend_y + 10 + i * 20), size=(10, 10), fill=colors[i]))
    dwg.add(dwg.text(category, insert=(legend_x + 25, legend_y + 20 + i * 20), font_size=12))

# Show Python version
dwg.add(dwg.text('Python version', insert=(650, 50), font_size=12))
dwg.add(dwg.text(sys.version, insert=(650, 70), font_size=10))

# Save SVG file
dwg.save()
