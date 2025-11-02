import gradio as gr
import matplotlib.pyplot as plt
import matplotlib.patches as patches
from matplotlib.animation import FuncAnimation
import numpy as np
from io import BytesIO
import base64

# Historical researchers of perfect numbers - Enhanced HTML version
MATHEMATICIANS = """
<div style='background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); padding: 25px; border-radius: 15px; box-shadow: 0 8px 16px rgba(0,0,0,0.2); color: white; font-family: Arial, sans-serif;'>
    <h2 style='text-align: center; margin-top: 0; font-size: 24px; text-shadow: 2px 2px 4px rgba(0,0,0,0.3);'>🎓 Notable Mathematicians & Their Contributions</h2>
    
    <div style='background: rgba(255,255,255,0.15); padding: 15px; border-radius: 10px; margin: 15px 0; border-left: 5px solid #ffd700;'>
        <strong style='font-size: 16px; color: #ffd700;'>⭐ Euclid</strong> <em style='color: #e0e0e0;'>(c. 300 BCE)</em><br/>
        <span style='margin-left: 20px; line-height: 1.6;'>Proved that 2<sup>(p-1)</sup> × (2<sup>p</sup> - 1) generates perfect numbers when 2<sup>p</sup> - 1 is prime</span>
    </div>
    
    <div style='background: rgba(255,255,255,0.15); padding: 15px; border-radius: 10px; margin: 15px 0; border-left: 5px solid #ff6b6b;'>
        <strong style='font-size: 16px; color: #ff6b6b;'>⭐ Leonhard Euler</strong> <em style='color: #e0e0e0;'>(1707-1783)</em><br/>
        <span style='margin-left: 20px; line-height: 1.6;'>Proved all even perfect numbers follow Euclid's formula</span>
    </div>
    
    <div style='background: rgba(255,255,255,0.15); padding: 15px; border-radius: 10px; margin: 15px 0; border-left: 5px solid #4ecdc4;'>
        <strong style='font-size: 16px; color: #4ecdc4;'>⭐ Marin Mersenne</strong> <em style='color: #e0e0e0;'>(1588-1648)</em><br/>
        <span style='margin-left: 20px; line-height: 1.6;'>Studied primes of form 2<sup>p</sup> - 1 (Mersenne primes), linked to perfect numbers</span>
    </div>
    
    <div style='background: rgba(255,255,255,0.15); padding: 15px; border-radius: 10px; margin: 15px 0; border-left: 5px solid #95e1d3;'>
        <strong style='font-size: 16px; color: #95e1d3;'>⭐ Niccolò Paganini</strong><br/>
        <span style='margin-left: 20px; line-height: 1.6;'>Not the violinist! Ancient Greek mathematician who studied perfect numbers</span>
    </div>
    
    <div style='background: rgba(255,255,255,0.15); padding: 15px; border-radius: 10px; margin: 15px 0; border-left: 5px solid #f38181;'>
        <strong style='font-size: 16px; color: #f38181;'>⭐ René Descartes</strong> <em style='color: #e0e0e0;'>(1596-1650)</em><br/>
        <span style='margin-left: 20px; line-height: 1.6;'>Conjectured properties about odd perfect numbers</span>
    </div>
    
    <div style='background: rgba(255,255,255,0.15); padding: 15px; border-radius: 10px; margin: 15px 0; border-left: 5px solid #aa96da;'>
        <strong style='font-size: 16px; color: #aa96da;'>⭐ Pierre de Fermat</strong> <em style='color: #e0e0e0;'>(1607-1665)</em><br/>
        <span style='margin-left: 20px; line-height: 1.6;'>Contributed to number theory including perfect number properties</span>
    </div>
    
    <div style='background: rgba(255,255,255,0.15); padding: 15px; border-radius: 10px; margin: 15px 0; border-left: 5px solid #fcbad3;'>
        <strong style='font-size: 16px; color: #fcbad3;'>⭐ Pythagoras</strong> <em style='color: #e0e0e0;'>(c. 570-495 BCE)</em><br/>
        <span style='margin-left: 20px; line-height: 1.6;'>Ancient Greek philosopher who ascribed mystical properties to perfect numbers</span>
    </div>
    
    <div style='background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%); padding: 20px; border-radius: 10px; margin-top: 25px; text-align: center; box-shadow: 0 4px 8px rgba(0,0,0,0.2);'>
        <h3 style='margin: 0 0 10px 0; font-size: 20px; color: white; text-shadow: 2px 2px 4px rgba(0,0,0,0.3);'>📊 Known Perfect Numbers</h3>
        <p style='margin: 10px 0; font-size: 16px; line-height: 1.6;'>Only <strong style='font-size: 22px; color: #ffd700;'>51</strong> perfect numbers have been discovered (as of 2024)</p>
        <p style='margin: 10px 0; font-size: 14px;'>The first few:</p>
        <p style='font-size: 18px; font-weight: bold; color: #ffd700; text-shadow: 1px 1px 2px rgba(0,0,0,0.3);'>6, 28, 496, 8128, 33550336...</p>
    </div>
</div>
"""

def prime_factorization(n):
    """Get prime factorization of n"""
    factors = []
    d = 2
    temp = n
    while d * d <= temp:
        while temp % d == 0:
            factors.append(d)
            temp //= d
        d += 1
    if temp > 1:
        factors.append(temp)
    return factors

def divisors(n):
    """Find all divisors of n"""
    divs = []
    for i in range(1, int(n**0.5) + 1):
        if n % i == 0:
            divs.append(i)
            if i != n // i:
                divs.append(n // i)
    return sorted(divs)

def classify_number(n, proper_sum):
    """Classify number as perfect, abundant, or deficient"""
    if proper_sum == n:
        return "Perfect", "✅"
    elif proper_sum > n:
        return "Abundant", "📈"
    else:
        return "Deficient", "📉"

def check_perfect(n):
    """Check if number is perfect and return detailed info"""
    if n <= 1:
        return False, [], 0, "Invalid", ""
    
    divs = divisors(n)
    proper_divs = [d for d in divs if d != n]
    proper_sum = sum(proper_divs)
    classification, emoji = classify_number(n, proper_sum)
    
    return proper_sum == n, divs, proper_sum, classification, emoji

def create_enhanced_visualization(n):
    """Create comprehensive visualization with multiple plots"""
    n = int(n)
    if n <= 0 or n > 1000000:
        return "Please enter a positive integer between 1 and 1,000,000.", None
    
    is_perfect, divs, proper_sum, classification, emoji = check_perfect(n)
    proper_divs = [d for d in divs if d != n]
    
    # Create figure with multiple subplots
    fig = plt.figure(figsize=(16, 10))
    fig.patch.set_facecolor('#f0f0f0')
    
    # Define color scheme
    if classification == "Perfect":
        color_scheme = plt.cm.Greens
        main_color = '#2ecc71'
    elif classification == "Abundant":
        color_scheme = plt.cm.Blues
        main_color = '#3498db'
    else:
        color_scheme = plt.cm.Reds
        main_color = '#e74c3c'
    
    # 1. PIE CHART - Divisor Distribution
    ax1 = plt.subplot(2, 3, 1)
    if proper_divs:
        colors = color_scheme(np.linspace(0.3, 0.9, len(proper_divs)))
        wedges, texts, autotexts = ax1.pie(
            proper_divs, 
            labels=[str(d) for d in proper_divs],
            autopct='%1.1f%%',
            startangle=90,
            colors=colors,
            explode=[0.05] * len(proper_divs),
            shadow=True
        )
        for autotext in autotexts:
            autotext.set_color('white')
            autotext.set_fontweight('bold')
    ax1.set_title(f'Proper Divisors of {n}', fontsize=12, fontweight='bold', pad=20)
    
    # 2. BAR CHART - Divisor Values
    ax2 = plt.subplot(2, 3, 2)
    if proper_divs:
        bars = ax2.bar(range(len(proper_divs)), proper_divs, color=colors, edgecolor='black', linewidth=1.5)
        ax2.set_xticks(range(len(proper_divs)))
        ax2.set_xticklabels([str(d) for d in proper_divs], rotation=45, ha='right')
        ax2.set_ylabel('Value', fontweight='bold')
        ax2.set_title('Divisor Magnitudes', fontsize=12, fontweight='bold', pad=20)
        ax2.grid(axis='y', alpha=0.3, linestyle='--')
        
        # Add value labels on bars
        for bar in bars:
            height = bar.get_height()
            ax2.text(bar.get_x() + bar.get_width()/2., height,
                    f'{int(height)}',
                    ha='center', va='bottom', fontweight='bold')
    
    # 3. COMPARISON BAR - Sum vs Number
    ax3 = plt.subplot(2, 3, 3)
    comparison = [proper_sum, n]
    labels = [f'Sum of Divisors\n({proper_sum})', f'Number\n({n})']
    bars = ax3.bar(labels, comparison, color=[main_color, '#95a5a6'], edgecolor='black', linewidth=2)
    ax3.set_ylabel('Value', fontweight='bold')
    ax3.set_title(f'{classification} Number Analysis {emoji}', fontsize=12, fontweight='bold', pad=20)
    ax3.grid(axis='y', alpha=0.3, linestyle='--')
    
    # Add difference annotation
    diff = abs(proper_sum - n)
    diff_pct = (diff / n) * 100
    ax3.text(0.5, max(comparison) * 0.5, 
            f'Difference: {diff}\n({diff_pct:.1f}%)',
            ha='center', va='center',
            bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.8),
            fontsize=10, fontweight='bold')
    
    # 4. DIVISOR PAIRS VISUALIZATION
    ax4 = plt.subplot(2, 3, 4)
    ax4.axis('off')
    
    # Show divisor pairs
    pairs_text = "🔗 **Divisor Pairs:**\n\n"
    sqrt_n = int(n**0.5)
    pairs = []
    for d in proper_divs:
        if d <= sqrt_n and d != n // d:
            pairs.append((d, n // d))
    
    for i, (d1, d2) in enumerate(pairs):
        pairs_text += f"{d1} × {d2} = {n}\n"
    
    if n in divs:
        if int(n**0.5)**2 == n:
            pairs_text += f"{int(n**0.5)} × {int(n**0.5)} = {n} ✓"
    
    ax4.text(0.1, 0.9, pairs_text, transform=ax4.transAxes,
            fontsize=10, verticalalignment='top', family='monospace',
            bbox=dict(boxstyle='round', facecolor='lightblue', alpha=0.7))
    
    # 5. PRIME FACTORIZATION
    ax5 = plt.subplot(2, 3, 5)
    ax5.axis('off')
    
    prime_factors = prime_factorization(n)
    factor_text = f"🔢 **Prime Factorization of {n}:**\n\n"
    
    if prime_factors:
        # Count occurrences
        from collections import Counter
        factor_counts = Counter(prime_factors)
        factor_parts = []
        for prime in sorted(factor_counts.keys()):
            count = factor_counts[prime]
            if count == 1:
                factor_parts.append(f"{prime}")
            else:
                factor_parts.append(f"{prime}^{count}")
        factor_text += " × ".join(factor_parts)
    else:
        factor_text += "1 (unity)"
    
    factor_text += f"\n\n📊 **Number Properties:**\n"
    factor_text += f"• Total divisors: {len(divs)}\n"
    factor_text += f"• Proper divisors: {len(proper_divs)}\n"
    factor_text += f"• Sum of all divisors: {sum(divs)}\n"
    factor_text += f"• Classification: {classification} {emoji}"
    
    ax5.text(0.1, 0.9, factor_text, transform=ax5.transAxes,
            fontsize=10, verticalalignment='top', family='monospace',
            bbox=dict(boxstyle='round', facecolor='lightyellow', alpha=0.7))
    
    # 6. MATHEMATICAL FORMULA
    ax6 = plt.subplot(2, 3, 6)
    ax6.axis('off')
    
    formula_text = "📐 **Perfect Number Definition:**\n\n"
    formula_text += "A perfect number equals the sum\n"
    formula_text += "of its proper divisors:\n\n"
    
    if proper_divs:
        sum_parts = " + ".join([str(d) for d in proper_divs])
        if len(sum_parts) > 50:
            # Truncate if too long
            sum_parts = sum_parts[:47] + "..."
        formula_text += f"{sum_parts}\n= {proper_sum}\n\n"
    
    if is_perfect:
        formula_text += f"✅ {proper_sum} = {n}\n"
        formula_text += f"Therefore, {n} is PERFECT! 🎉"
    else:
        formula_text += f"❌ {proper_sum} ≠ {n}\n"
        if classification == "Abundant":
            formula_text += f"Sum exceeds number\n(Abundant)"
        else:
            formula_text += f"Sum is less than number\n(Deficient)"
    
    ax6.text(0.1, 0.9, formula_text, transform=ax6.transAxes,
            fontsize=10, verticalalignment='top', family='monospace',
            bbox=dict(boxstyle='round', facecolor='lightgreen' if is_perfect else 'lightcoral', alpha=0.7))
    
    plt.tight_layout(pad=3.0)
    
    # Generate detailed message with HTML formatting
    msg = f"""
    <div style='font-family: Arial, sans-serif; background: linear-gradient(to right, #e0f7fa, #e1bee7); padding: 25px; border-radius: 15px; box-shadow: 0 4px 12px rgba(0,0,0,0.15);'>
        <div style='background: linear-gradient(135deg, #1e3c72 0%, #2a5298 100%); color: white; padding: 20px; border-radius: 10px; margin-bottom: 20px; text-align: center; box-shadow: 0 4px 8px rgba(0,0,0,0.2);'>
            <h1 style='margin: 0; font-size: 28px; text-shadow: 2px 2px 4px rgba(0,0,0,0.3);'>🔍 ANALYSIS OF NUMBER: {n}</h1>
        </div>
        
        <div style='background: {"linear-gradient(135deg, #11998e 0%, #38ef7d 100%)" if is_perfect else "linear-gradient(135deg, #ee0979 0%, #ff6a00 100%)" if classification == "Abundant" else "linear-gradient(135deg, #fc4a1a 0%, #f7b733 100%)"}; padding: 20px; border-radius: 10px; margin-bottom: 20px; box-shadow: 0 4px 8px rgba(0,0,0,0.2);'>
            <h2 style='color: white; margin-top: 0; font-size: 22px; text-shadow: 2px 2px 4px rgba(0,0,0,0.3);'>📌 Classification: {classification} Number {emoji}</h2>
        </div>
        
        <div style='background: white; padding: 20px; border-radius: 10px; margin-bottom: 20px; box-shadow: 0 2px 6px rgba(0,0,0,0.1); border-left: 6px solid #2196F3;'>
            <h3 style='color: #1976D2; margin-top: 0;'>📊 Divisor Information</h3>
            <p style='font-size: 16px; line-height: 1.8; color: #000;'><strong style='color: #000;'>All Divisors:</strong> <span style='color: #0D47A1; font-weight: bold;'>{divs}</span></p>
            <p style='font-size: 16px; line-height: 1.8; color: #000;'><strong style='color: #000;'>Proper Divisors (excluding {n}):</strong> <span style='color: #0D47A1; font-weight: bold;'>{proper_divs}</span></p>
        </div>
        
        <div style='background: white; padding: 20px; border-radius: 10px; margin-bottom: 20px; box-shadow: 0 2px 6px rgba(0,0,0,0.1); border-left: 6px solid #FF9800;'>
            <h3 style='color: #F57C00; margin-top: 0;'>🧮 Sum Calculation</h3>
            <p style='font-size: 18px; line-height: 1.8; font-weight: bold;'>
                {' + '.join([f"<span style='background: #FFE0B2; color: #BF360C; padding: 3px 8px; border-radius: 5px; margin: 2px; display: inline-block;'>{d}</span>" for d in proper_divs])} = <span style='background: #FF6F00; color: white; padding: 5px 12px; border-radius: 5px;'>{proper_sum}</span>
            </p>
        </div>
        
        <div style='background: {"linear-gradient(135deg, #00b09b 0%, #96c93d 100%)" if is_perfect else "linear-gradient(135deg, #eb3349 0%, #f45c43 100%)"}; padding: 25px; border-radius: 10px; box-shadow: 0 4px 8px rgba(0,0,0,0.2);'>
            <h3 style='color: white; margin-top: 0; font-size: 20px; text-shadow: 2px 2px 4px rgba(0,0,0,0.3);'>✨ Result</h3>
            <p style='font-size: 24px; line-height: 1.8; color: white; font-weight: bold; text-shadow: 1px 1px 2px rgba(0,0,0,0.5);'>
                {"✅" if is_perfect else "❌"} <span style='background: rgba(0,0,0,0.3); padding: 5px 10px; border-radius: 5px;'>{proper_sum}</span> {"=" if is_perfect else "≠"} <span style='background: rgba(0,0,0,0.3); padding: 5px 10px; border-radius: 5px;'>{n}</span>
            </p>
            <p style='font-size: 18px; color: white; line-height: 1.6; text-shadow: 1px 1px 2px rgba(0,0,0,0.5);'>
                {"🎉 <strong>PERFECT NUMBER!</strong> This is one of the rare perfect numbers!" if is_perfect else f"<strong>NOT PERFECT</strong><br/>{'The sum (<strong>' + str(proper_sum) + '</strong>) is greater than the number (<strong>' + str(n) + '</strong>)<br/>Excess: <strong>' + str(proper_sum - n) + '</strong>' if classification == 'Abundant' else 'The sum (<strong>' + str(proper_sum) + '</strong>) is less than the number (<strong>' + str(n) + '</strong>)<br/>Deficiency: <strong>' + str(n - proper_sum) + '</strong>'}"}
            </p>
        </div>
        
        <div style='margin-top: 30px;'>
            {MATHEMATICIANS}
        </div>
    </div>
    """
    
    return msg, fig

# Create Gradio interface
with gr.Blocks(theme=gr.themes.Soft(), title="Perfect Number Explorer") as demo:
    gr.Markdown("""
    # 🔢 Perfect Number Visualizer & Explorer
    
    ### What are Perfect Numbers?
    A **perfect number** is a positive integer that equals the sum of its proper divisors (divisors excluding the number itself).
    
    **Example:** 6 is perfect because 1 + 2 + 3 = 6
    
    ### Try these perfect numbers: 6, 28, 496, 8128
    """)
    
    with gr.Row():
        with gr.Column(scale=1):
            number_input = gr.Number(
                label="Enter a Number (1 - 1,000,000)", 
                value=6,
                precision=0
            )
            analyze_btn = gr.Button("🔍 Analyze Number", variant="primary", size="lg")
            
            gr.Markdown("""
            ### Quick Facts:
            - Only 51 perfect numbers are known
            - All known perfect numbers are even
            - No odd perfect number has ever been found
            - Perfect numbers are extremely rare!
            """)
    
    with gr.Row():
        result_text = gr.HTML(
            label="📊 Detailed Analysis"
        )
    
    with gr.Row():
        plot_output = gr.Plot(label="📈 Visual Analysis")
    
    analyze_btn.click(
        fn=create_enhanced_visualization,
        inputs=number_input,
        outputs=[result_text, plot_output]
    )
    
    # Auto-analyze on load
    demo.load(
        fn=create_enhanced_visualization,
        inputs=number_input,
        outputs=[result_text, plot_output]
    )

if __name__ == "__main__":
    demo.launch()