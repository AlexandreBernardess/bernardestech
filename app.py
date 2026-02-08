from flask import Flask, url_for

app = Flask(__name__)

# 1. ESTILOS (CSS) - Blindado contra erros de chaves
css_style = """
<style>
    :root {
        --primary: #00d2ff; --accent: #ff9f43; --bg: #010101;
        --card-bg: #080808; --glass: rgba(255, 255, 255, 0.05);
        --text-gray: #b0b0b0;
    }
    * { box-sizing: border-box; scroll-behavior: smooth; }
    body { font-family: 'Poppins', sans-serif; background-color: var(--bg); color: white; margin: 0; overflow-x: hidden; }

    /* ANIMAÇÕES */
    .reveal { opacity: 0; transform: translateY(30px); transition: all 0.8s ease-out; }
    .reveal.active { opacity: 1; transform: translateY(0); }
    .show-now { opacity: 1 !important; transform: translateY(0) !important; }

    /* NAVBAR */
    .navbar {
        display: flex; justify-content: space-between; align-items: center;
        padding: 15px 5%; position: fixed; width: 100%; top: 0; z-index: 1000;
        background: rgba(1, 1, 1, 0.9); backdrop-filter: blur(15px); border-bottom: 1px solid rgba(255,255,255,0.05);
    }
    .nav-logo { font-size: 1.4em; font-weight: 700; text-transform: uppercase; letter-spacing: 1px; }
    .nav-logo span { color: var(--accent); }
    .nav-links { display: flex; gap: 20px; align-items: center; }
    .nav-links a { text-decoration: none; color: white; font-weight: 500; font-size: 0.8em; }

    /* HEADER COM ORÇAMENTO NO TOPO */
    header {
        min-height: 100vh; display: flex; align-items: center; justify-content: space-between;
        padding: 120px 8% 60px; gap: 40px;
    }
    .header-content { flex: 1.2; text-align: left; }
    .logo-main { width: 220px; filter: drop-shadow(0 0 15px rgba(0,210,255,0.3)); margin-bottom: 15px; }
    h1 { font-size: 3em; line-height: 1.1; margin: 0 0 10px; text-transform: uppercase; background: linear-gradient(to right, white, var(--primary)); -webkit-background-clip: text; -webkit-text-fill-color: transparent; }
    .phrase-elite { color: var(--text-gray); font-size: 1.1em; margin-bottom: 25px; line-height: 1.5; max-width: 500px; }

    /* FORMULÁRIO HERO */
    .hero-form { 
        background: rgba(255,255,255,0.03); border: 1px solid var(--glass); 
        padding: 25px; border-radius: 20px; margin-top: 10px;
        box-shadow: 0 10px 30px rgba(0,0,0,0.5);
    }
    .hero-form input, .hero-form textarea { 
        width: 100%; padding: 12px; margin-bottom: 10px; background: #000; 
        border: 1px solid #222; color: white; border-radius: 8px; outline: none;
    }
    
    .avatar-side-container { flex: 0.8; display: flex; flex-direction: column; align-items: center; position: relative; }
    .avatar-side-img { width: 100%; max-width: 300px; border-radius: 50%; border: 4px solid var(--accent); position: relative; z-index: 2; box-shadow: 0 0 40px rgba(255,159,67,0.15); }

    @media (max-width: 950px) {
        header { flex-direction: column; text-align: center; }
        .header-content { text-align: center; }
        .phrase-elite { margin: 0 auto 25px; }
        .nav-links { display: none; }
    }

    /* CARDS */
    section { padding: 80px 8%; }
    .section-header { text-align: center; margin-bottom: 50px; }
    .tagline { color: var(--accent); font-weight: bold; letter-spacing: 2px; text-transform: uppercase; font-size: 0.8em; margin-bottom: 10px; display: block; }
    .section-title { font-size: 2.2em; text-transform: uppercase; }
    .section-title span { color: var(--primary); }

    .grid-universal { display: grid; grid-template-columns: repeat(auto-fit, minmax(200px, 1fr)); gap: 25px; }
    .card { background: var(--bg-card); border: 1px solid var(--glass); padding: 35px 20px; border-radius: 20px; text-align: center; transition: 0.3s; }
    .card:hover { border-color: var(--primary); transform: translateY(-5px); }
    .card i { font-size: 2.8em; color: var(--primary); margin-bottom: 20px; }
    .icon-accent { color: var(--accent) !important; }

    /* PREÇOS RESTRITOS */
    .price-details summary { background: var(--bg-card); padding: 18px; border-radius: 12px; cursor: pointer; border: 1px solid var(--glass); text-align: center; font-weight: bold; color: var(--primary); list-style: none; }
    .price-table { width: 100%; border-collapse: collapse; margin-top: 10px; }
    .price-table td { padding: 15px; border-bottom: 1px solid var(--glass); font-size: 0.95em; }
    .price-tag { color: var(--accent); font-weight: bold; text-align: right; }

    /* ANTES E DEPOIS */
    .ba-grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(220px, 1fr)); gap: 25px; max-width: 700px; margin: 0 auto; }
    .ba-frame { border-radius: 15px; overflow: hidden; border: 2px solid var(--glass); position: relative; }
    .ba-frame img { width: 100%; display: block; }
    .ba-label { position: absolute; top: 12px; left: 12px; background: var(--accent); color: black; font-weight: bold; padding: 4px 12px; border-radius: 20px; font-size: 0.7em; z-index: 5; }

    /* WHATSAPP FLUTUANTE */
    .wpp-float { position: fixed; bottom: 30px; right: 30px; background: #25d366; width: 65px; height: 65px; border-radius: 50%; display: flex; justify-content: center; align-items: center; font-size: 35px; color: white; z-index: 1000; text-decoration: none; box-shadow: 0 10px 25px rgba(0,0,0,0.5); }
    
    footer { padding: 60px 5%; text-align: center; color: #555; border-top: 1px solid var(--glass); margin-top: 50px; }
</style>
"""

@app.route("/")
def home():
    img_logo = url_for('static', filename='logo.png')
    img_avatar = url_for('static', filename='avatar.png')
    img_antes = url_for('static', filename='antes.png')
    img_depois = url_for('static', filename='depois.png')

    return f"""
    <!DOCTYPE html>
    <html lang="pt-br">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>Bernardes Tech | Itabuna Especialista</title>
        <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.0/css/all.min.css">
        <link href="https://fonts.googleapis.com/css2?family=Poppins:wght@400;600;700&display=swap" rel="stylesheet">
        {css_style}
    </head>
    <body>
        <div style="position:fixed; top:0; left:0; width:100%; height:100%; z-index:-10; background:black;"></div>
        
        <nav class="navbar">
            <div class="nav-logo">Bernardes <span>Tech</span></div>
            <div class="nav-links">
                <a href="#inicio">Início</a>
                <a href="#servicos">Serviços</a>
                <a href="#processo">Processo</a>
                <a href="#precos">Preços</a>
                <a href="#faq">Dúvidas</a>
            </div>
        </nav>

        <header id="inicio">
            <div class="header-content show-now">
                <img src="{img_logo}" alt="Logo" class="logo-main">
                <h1>Restauração de <span>Elite</span></h1>
                
                <p class="phrase-elite">Especialista em Apple e Android em Itabuna. Devolvemos a vida ao seu aparelho com peças de alta performance e garantia.</p>
                
                <div class="hero-form">
                    <p style="margin-top:0; color:var(--primary); font-weight:bold; font-size:0.9em;">ORÇAMENTO RÁPIDO:</p>
                    <input type="text" id="nome" placeholder="Seu Nome">
                    <input type="text" id="modelo" placeholder="Modelo do Aparelho">
                    <textarea id="problema" rows="2" placeholder="Qual o defeito?"></textarea>
                    <button onclick="enviar()" style="width:100%; padding:14px; background:#25d366; color:white; border:none; border-radius:8px; font-weight:bold; cursor:pointer;">
                        <i class="fab fa-whatsapp"></i> ENVIAR SOLICITAÇÃO
                    </button>
                </div>
            </div>

            <div class="avatar-side-container show-now">
                <img src="{img_avatar}" alt="Avatar" class="avatar-side-img">
                <a href="https://www.instagram.com/xandebernardess/" target="_blank" style="margin-top:15px; color:var(--accent); text-decoration:none; font-weight:bold; font-size:0.9em;">
                    <i class="fab fa-instagram"></i> @xandebernardess
                </a>
            </div>
        </header>

        

        <section id="servicos">
            <div class="section-header reveal">
                <span class="tagline">Especialidades</span>
                <h2 class="section-title">Nossos <span>Serviços</span></h2>
            </div>
            <div class="grid-universal reveal">
                <div class="card"><i class="fas fa-mobile-screen"></i><h3>Telas</h3><p>Qualidade OLED e Original.</p></div>
                <div class="card"><i class="fas fa-microchip"></i><h3>Placas</h3><p>Reparos em Microsoldagem.</p></div>
                <div class="card"><i class="fas fa-battery-bolt"></i><h3>Baterias</h3><p>Ciclo novo e Saúde 100%.</p></div>
                <div class="card"><i class="fas fa-broom"></i><h3>Limpeza</h3><p>Desoxidação Profissional.</p></div>
            </div>
        </section>

        <section id="processo" style="background:rgba(255,255,255,0.01);">
            <div class="section-header reveal">
                <span class="tagline">Transparência Total</span>
                <h2 class="section-title">O Processo <span>Bernardes</span></h2>
            </div>
            <div class="grid-universal reveal">
                <div class="card"><i class="fas fa-comments-dollar icon-accent"></i><h4>1. Avaliação</h4><p>Diagnóstico via WhatsApp.</p></div>
                <div class="card"><i class="fas fa-microscope icon-accent"></i><h4>2. Análise</h4><p>Testes técnicos na bancada.</p></div>
                <div class="card"><i class="fas fa-screwdriver-wrench icon-accent"></i><h4>3. Reparo</h4><p>Execução técnica precisa.</p></div>
                <div class="card"><i class="fas fa-shield-heart icon-accent"></i><h4>4. Entrega</h4><p>Aparelho pronto com Garantia.</p></div>
            </div>
        </section>

        <section id="precos">
            <h2 class="section-title reveal" style="text-align:center;">Tabela de <span>Preços</span></h2>
            <details class="price-details reveal">
                <summary>CLIQUE PARA VER A TABELA</summary>
                <div style="background:#050505; padding:25px; border-radius:0 0- 15px 15px; border:1px solid var(--glass);">
                    <table class="price-table">
                        <tr><td>Troca de Tela (OLED)</td><td class="price-tag">Sob Consulta</td></tr>
                        <tr><td>Troca de Tela (Básica)</td><td class="price-tag">A partir R$ 180</td></tr>
                        <tr><td>Troca de Bateria</td><td class="price-tag">A partir R$ 120</td></tr>
                        <tr><td>Reparo de Conector</td><td class="price-tag">A partir R$ 90</td></tr>
                        <tr><td>Limpeza Técnica</td><td class="price-tag">R$ 100 Fixo</td></tr>
                    </table>
                </div>
            </details>
        </section>

        <section id="antes-depois">
            <h2 class="section-title reveal" style="text-align:center;">Resultados <span>Reais</span></h2>
            <div class="ba-grid reveal">
                <div class="ba-frame" style="border-color:#ff5252;"><span class="ba-label" style="background:#ff5252; color:white;">ANTES</span><img src="{img_antes}"></div>
                <div class="ba-frame" style="border-color:var(--accent);"><span class="ba-label">PADRÃO BERNARDES TECH</span><img src="{img_depois}"></div>
            </div>
        </section>

        <section id="faq" style="background:rgba(255,255,255,0.01);">
            <h2 class="section-title reveal" style="text-align:center;">Dúvidas <span>Frequentes</span></h2>
            <div class="reveal" style="max-width:700px; margin:0 auto;">
                <details style="background:var(--bg-card); padding:15px; border-radius:12px; margin-bottom:10px; border:1px solid var(--glass); text-align:left;">
                    <summary style="cursor:pointer; font-weight:bold;">Qual o tempo de garantia?</summary>
                    <p style="padding-top:10px; color:#888;">Oferecemos 90 dias de garantia total contra qualquer defeito de fabricação.</p>
                </details>
                <details style="background:var(--bg-card); padding:15px; border-radius:12px; margin-bottom:10px; border:1px solid var(--glass); text-align:left;">
                    <summary style="cursor:pointer; font-weight:bold;">O conserto apaga meus dados?</summary>
                    <p style="padding-top:10px; color:#888;">Na grande maioria dos casos (tela/bateria/carga), seus dados permanecem intactos.</p>
                </details>
            </div>
        </section>

        <footer>
            &copy; 2026 Bernardes Tech - Itabuna, Bahia.<br>
            Foco em Tecnologia e Qualidade Premium.
        </footer>

        <a href="https://wa.me/5573991673294" class="wpp-float" target="_blank"><i class="fab fa-whatsapp"></i></a>

        <script>
            function reveal() {{
                var reveals = document.querySelectorAll(".reveal");
                for (var i = 0; i < reveals.length; i++) {{
                    var windowHeight = window.innerHeight;
                    var elementTop = reveals[i].getBoundingClientRect().top;
                    if (elementTop < windowHeight - 100) {{ reveals[i].classList.add("active"); }}
                }}
            }}
            window.addEventListener("scroll", reveal);
            window.onload = reveal;

            function enviar() {{
                const n = document.getElementById('nome').value;
                const m = document.getElementById('modelo').value;
                const p = document.getElementById('problema').value;
                if(!n || !m) {{ alert("Preencha nome e modelo!"); return; }}
                const texto = `Olá Xande! Me chamo ${{n}}. Orçamento para o ${{m}}: ${{p}}. Vim pelo site!`;
                window.open(`https://wa.me/5573991673294?text=${{encodeURIComponent(texto)}}`, '_blank');
            }}
        </script>
    </body>
    </html>
    """

if __name__ == "__main__":
    app.run(debug=True)