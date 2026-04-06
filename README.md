# Full-Wave-Rectifier-Circuit-Simulation-
A full-wave rectifier simulation demonstrates how an AC signal is converted into a pulsating DC signal using diodes. Below is a complete Python simulation using NumPy and Matplotlib.

This project simulates a Full Wave Rectifier using Python. It demonstrates how an alternating current (AC) signal is converted into a pulsating direct current (DC) signal by rectifying both positive and negative halves of the waveform.
 
 🎯 Objectives
Understand the working of a full-wave rectifier
Visualize AC to DC conversion
Plot input and output waveforms using Python
🛠️ Technologies Used
Python 3
NumPy (for numerical computations)
Matplotlib (for plotting graphs)

📂 Project Structure

full_wave_rectifier/
│
├── rectifier.py      # Main simulation script
├── README.md         # Project documentation

⚙️ Installation & Setup
Install Python (if not already installed)
Install required libraries:
Bash
pip install numpy matplotlib
Run the script:
Bash
python rectifier.py

💻 Code Explanation
Input Signal (Vin)
A sine wave representing AC voltage:
Python
Vin = np.sin(t)
Rectified Output (Vout)
Absolute value of input signal:
Python
Vout = np.abs(Vin)
Plotting
Displays both input and output waveforms for comparison.

🧠 Learning Outcome
After completing this project, you will:
Understand rectification concepts
Gain experience with signal processing basics
Learn data visualization using Matplotlib

📜 License
This project is open-source and free to use for educational purposes.
