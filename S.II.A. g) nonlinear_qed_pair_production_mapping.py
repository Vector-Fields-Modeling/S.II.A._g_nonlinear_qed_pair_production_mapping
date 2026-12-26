import matplotlib.pyplot as plt 
import matplotlib.patches as patches 
import numpy as np 

# Figure configuration with scientific publication style 
plt.rcParams['savefig.dpi'] = 300
fig, ax = plt.subplots(figsize=(11, 7), dpi=100) 
ax.set_xlim(-1, 11) 
ax.set_ylim(-3.2, 4)  # Expanded slightly downward to cleanly fit the value note
ax.axis('off') 

# 1. Exawatt Laser Beam (Oscillating electromagnetic background) 
x_laser = np.linspace(4, 9, 500) 
y_laser_top = 2.5 * np.sin(2 * np.pi * 1.5 * x_laser) * np.exp(-(x_laser-6.5)**2 / 2) 
y_laser_bot = -2.5 * np.sin(2 * np.pi * 1.5 * x_laser) * np.exp(-(x_laser-6.5)**2 / 2) 

# Draw envelope of the focused laser pulse 
ax.fill_between(x_laser, y_laser_bot, y_laser_top, color='gainsboro', alpha=0.3, 
                 label='Focused Laser Pulse') 
ax.plot(x_laser, y_laser_top, color='tab:blue', lw=1, alpha=0.4, ls='--') 
ax.plot(x_laser, y_laser_bot, color='tab:blue', lw=1, alpha=0.4, ls='--') 

# Laser wavefront waves (Strong Electric Field) 
x_waves = np.linspace(5, 8, 100) 
for offset in [-0.5, 0, 0.5]: 
    y_wave = 1.5 * np.sin(2 * np.pi * 2 * x_waves) * np.exp(-(x_waves-6.5)**2 / 1.5) + offset 
    ax.plot(x_waves, y_wave, color='tab:blue', alpha=0.25, lw=0.8) 

# Laser field intensity vector 
ax.annotate('', xy=(6.5, 2.2), xytext=(6.5, -2.2), 
            arrowprops=dict(arrowstyle='<->', color='tab:blue', lw=2)) 
ax.text(6.7, 1.8, r'$E_{\mathrm{focus}} \sim 2 \times 10^{-3} E_S$', 
        color='tab:blue', fontsize=11, weight='bold') 

# 2. Step 1: Incoming ultra-relativistic electron (Furry / Volkov Double Line) 
ax.annotate('', xy=(4.5, 0.04), xytext=(0, 0.04), arrowprops=dict(arrowstyle='-', color='tab:red', lw=1.5))
ax.annotate('', xy=(4.5, -0.04), xytext=(0, -0.04), arrowprops=dict(arrowstyle='->', color='tab:red', lw=1.5, mutation_scale=15)) 
ax.text(2, 0.3, r'$e^-$ Volkov Propagator', color='tab:red', fontsize=11, ha='center', weight='bold') 
ax.text(2, -0.4, r'$\gamma \approx 5000$', color='tab:red', fontsize=11, ha='center') 

# 3. Collision Point 1 (Nonlinear Compton Scattering Furry Vertex) 
ax.plot(4.5, 0, 'o', color='gold', ms=10, markeredgecolor='darkorange', zorder=6) 
# Moved text down slightly to prevent overlapping with the trajectory
ax.text(3.8, -0.30, '1. Nonlinear\nCompton\n(Furry Vertex)', color='darkorange', fontsize=10, 
        ha='center', va='top', weight='bold') 

# Multiphoton background absorption indicators
for i in range(3): 
    ax.annotate('', xy=(4.5, 0), xytext=(4.1 + i*0.2, -1.5), 
                arrowprops=dict(arrowstyle='->', color='tab:blue', lw=1.2, connectionstyle="arc3,rad=0.2")) 
ax.text(3.7, -1.8, r'$n \times \omega_{\mathrm{laser}}$', color='tab:blue', fontsize=10) 

# 4. Step 2: Emission of the high-energy Gamma Photon 
x_gamma = np.linspace(4.5, 7.5, 100) 
y_gamma = 0.2 * np.sin(2 * np.pi * 4 * x_gamma) 
ax.plot(x_gamma, y_gamma, color='purple', lw=2.2) 
ax.text(5.4, 0.4, r'$\gamma_{\mathrm{high-energy}} \approx \gamma \cdot m_e c^2$' + '\n' + r'$5000 \times 0.511\ \mathrm{MeV}$'+ '\n' + r'$\approx 2.55\ \mathrm{GeV}$', color='purple', 
        fontsize=11, ha='center', weight='bold')

# The scattered electron continues as a single dashed line for clarity
ax.annotate('', xy=(6.5, -1.5), xytext=(4.5, 0), arrowprops=dict(arrowstyle='->', color='tab:red', lw=1.2, ls='--'))
ax.text(6.6, -1.6, r'$e^-_{\mathrm{scattered}}$', color='tab:red', fontsize=10) 

# 5. Interaction Point 2 (Nonlinear Breit-Wheeler Vertex) 
ax.plot(7.5, 0, 'X', markeredgecolor='crimson', color='tab:pink', ms=10, zorder=6) 

# Adjusted text placement upward to avoid intersecting with the gamma wave
ax.text(7.5, 0.5, '2. Nonlinear\nBreit-Wheeler\n(Pair Creation Vertex)', color='crimson', fontsize=10, 
        ha='center', va='bottom', weight='bold') 
ax.text(7.5, -0.5, r'$\chi_\gamma \sim 1$', color='crimson', fontsize=11, ha='center', va='top') 

# 6. Outgoing Electron-Positron pair creation (Double Volkov Lines)
# Positron (e+) double line
ax.annotate('', xy=(10, 1.23), xytext=(7.5, 0.03), arrowprops=dict(arrowstyle='-', color='darkblue', lw=1.5))
ax.annotate('', xy=(10, 1.17), xytext=(7.5, -0.03), arrowprops=dict(arrowstyle='->', color='darkblue', lw=1.5, mutation_scale=12))
ax.text(9.0, 1.4, r'$e^+$ (Positron Volkov)', color='darkblue', fontsize=11, ha='center', weight='bold') 

# Created Electron (e-) double line
ax.annotate('', xy=(10, -1.17), xytext=(7.5, 0.03), arrowprops=dict(arrowstyle='-', color='tab:red', lw=1.5))
ax.annotate('', xy=(10, -1.23), xytext=(7.5, -0.03), arrowprops=dict(arrowstyle='->', color='tab:red', lw=1.5, mutation_scale=12))
ax.text(9.0, -1.5, r'$e^-$ (Electron Volkov)', color='tab:red', fontsize=11, ha='center', weight='bold') 

# --- VALUE NOTE: Repositioned and perfectly padded at the bottom ---
value_text = (
    "Value Note:\n"
    "This mechanism represents a non-perturbative interaction governed\n"
    "by the Volkov propagator, rather than a classical billiard-ball collision."
)
ax.text(3.0, -2.6, value_text, fontsize=10.5, ha='center', va='center', weight='bold', color='#2c3e50',
        bbox=dict(facecolor='#fcfcfc', alpha=0.95, edgecolor='#bdc3c7', boxstyle='round,pad=0.6'))

# Title and box of the ultra-high vacuum chamber 
ax.text(5, 3.6, r'Phenomenological Mapping of Pair Production ($\chi_e \sim 1$)', 
        fontsize=14, ha='center', weight='bold', color='black') 
rect_vacuum = patches.Rectangle((-0.5, -3.1), 11.2, 6.4, linewidth=1.5, 
                                edgecolor='black', facecolor='none', ls='-') 
ax.add_patch(rect_vacuum) 
ax.text(-0.3, 3.0, 'Ultra-High Vacuum Chamber', fontsize=10, style='italic', 
        bbox=dict(facecolor='white', alpha=0.8, edgecolor='none')) 

plt.tight_layout() 
plt.show()
