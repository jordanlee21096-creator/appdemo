from flask import Flask, render_template, jsonify

app = Flask(__name__)

class Reaction:
    def __init__(self, name, equation, type, steps, condition):
        self.name = name
        self.equation = equation
        self.type = type
        self.steps = steps
        self.condition = condition

# Your reaction data
reactions = [
    Reaction(
        "Haber Process",
        "N₂ + 3H₂ ⇌ 2NH₃",
        "Synthesis",
        ["Mix gases in 1:3 ratio", "Compress at 200 atm", "Heat at 450°C with iron catalyst"],
        "High pressure (200 atm), 450°C, Iron catalyst"
    ),
    Reaction(
        "Photosynthesis",
        "6CO₂ + 6H₂O → C₆H₁₂O₆ + 6O₂",
        "Redox",
        ["Light absorption by chlorophyll", "Water splitting", "Carbon fixation"],
        "Sunlight, chlorophyll, water, CO₂"
    ),
    Reaction(
        "Sandmeyer Reaction",
        "ArN₂⁺Cl⁻ + CuX → ArX + N₂ (X = Cl, Br, CN)",
        "Substitution",
        ["Form diazonium salt from aromatic amine",
         "React with cuprous halide (CuCl, CuBr, CuCN)"],
        "Cold, aqueous solution; Cu(I) salt catalyst"
    ),
    Reaction(
        "Gattermann Reaction",
        "ArN₂⁺Cl⁻ + HX + Cu → ArX + N₂ + CuCl",
        "Substitution",
        ["Prepare diazonium salt from aromatic amine",
         "Treat with halogen acid (HCl, HBr) in presence of finely divided copper"],
        "Cu catalyst, acidic medium, room temperature"
    ),
     Reaction(
        "Finkelstein Reaction",
        "R–X + NaY → R–Y + NaX (X, Y = halogens)",
        "Halogen Exchange",
        ["React alkyl halide with sodium halide in acetone solution"],
        "Acetone solvent, reflux"
    ),
    Reaction(
        "Balz-Schiemann Reaction",
        "ArN₂⁺ BF₄⁻ → ArF + N₂ + BF₃",
        "Substitution",
        ["Generate diazonium tetrafluoroborate salt by treating aromatic amine",
         "Thermal decomposition of diazonium salt"],
        "Heat, dry conditions"
    ),
    Reaction(
        "Swarts Reaction",
        "R–Cl + SbF₃ → R–F + SbCl₃",
        "Halogen Exchange",
        ["Treat alkyl chloride with antimony trifluoride"],
        "Heat"
    ),
    Reaction(
        "Wurtz Reaction",
        "2R–X + 2Na → R–R + 2NaX",
        "Coupling",
        ["React alkyl halide with sodium metal in dry ether"],
        "Dry ether solvent, heat"
    ),
    Reaction(
        "Wurtz-Fittig Reaction",
        "Ar–X + R–X + 2Na → Ar–R + 2NaX",
        "Coupling",
        ["React aryl halide and alkyl halide with sodium metal"],
        "Dry ether solvent, heat"
    ),
    Reaction(
        "Fittig Reaction",
        "2Ar–X + 2Na → Ar–Ar + 2NaX",
        "Coupling",
        ["React aryl halides with sodium metal"],
        "Dry ether solvent, heat"
    ),
    Reaction(
        "Friedel-Crafts Alkylation",
        "Ar–H + R–X → Ar–R + HX",
        "Electrophilic Aromatic Substitution",
        ["React aromatic compound with alkyl halide",
         "Use Lewis acid catalyst such as AlCl₃"],
        "Anhydrous conditions, reflux"
    ),
    Reaction(
        "Friedel-Crafts Acylation",
        "Ar–H + R–COCl → Ar–COR + HCl",
        "Electrophilic Aromatic Substitution",
        ["React aromatic compound with acyl chloride",
         "Use Lewis acid catalyst such as AlCl₃"],
        "Anhydrous conditions, reflux"
    )
    # ... add all your other reactions here
]

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/api/reactions')
def get_reactions():
    # Convert reactions to dictionaries for JSON serialization
    reactions_data = []
    for reaction in reactions:
        reactions_data.append({
            'name': reaction.name,
            'equation': reaction.equation,
            'type': reaction.type,
            'steps': reaction.steps,
            'condition': reaction.condition
        })
    return jsonify(reactions_data)

if __name__ == '__main__':
    app.run(debug=True)