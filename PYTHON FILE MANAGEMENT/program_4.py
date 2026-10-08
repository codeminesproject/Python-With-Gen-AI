
location = "C:\\CodeMines\\CodeMines Files\\sample.txt"

file=open(location,"w")
file.writelines(["Sensex fell over 1,000 points, while Nifty closed at 22,231 amid rising oil prices and foreign investor outflows.",
                 "\nINDIA bloc leaders continued protests demanding action against Chief Election Commissioner Gyanesh Kumar",
                 "\nAir India suspended flights to Riyadh until October 10 following heightened security concerns in the region."])

print("file created")