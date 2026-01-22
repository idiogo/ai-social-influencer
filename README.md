# 🤖 AI Social Influencer

Gerador automático de vídeos com avatar virtual, narração por IA e visualizações de dados. Crie conteúdo profissional para redes sociais de forma automatizada.

## 📋 Visão Geral

Este projeto permite criar vídeos completos de forma automática a partir de um tópico. O sistema:

1. 📝 Pesquisa o tópico e cria um roteiro estruturado
2. 📊 Gera gráficos e visualizações relevantes
3. 🎤 Cria narração com voz natural (TTS)
4. 🎭 Gera vídeo com avatar virtual falando
5. 🎬 Compõe o vídeo final com todos os elementos
6. 📤 (Opcional) Faz upload para YouTube

## ✨ Características

- **Totalmente Automatizado**: Do tópico ao vídeo final
- **Modular**: Escolha os serviços que preferir (Claude/GPT, ElevenLabs/Google TTS, HeyGen/D-ID)
- **Escalável**: Comece local, migre para cloud facilmente
- **Customizável**: Controle total sobre roteiros, avatares e estilos
- **Multi-idioma**: Suporte para português e outros idiomas

## 🏗️ Arquitetura

```
┌─────────────────────────────────────────┐
│  Input: Tópico do vídeo                 │
└──────────────┬──────────────────────────┘
               ↓
┌─────────────────────────────────────────┐
│  Research Agent (Claude/GPT)            │
│  - Pesquisa o tópico                    │
│  - Cria roteiro estruturado             │
│  - Define visualizações                 │
└──────────────┬──────────────────────────┘
               ↓
┌─────────────────────────────────────────┐
│  Graphics Service (Plotly/Matplotlib)   │
│  - Gera gráficos e charts               │
└──────────────┬──────────────────────────┘
               ↓
┌─────────────────────────────────────────┐
│  Voice Service (ElevenLabs/Google)      │
│  - Converte roteiro em áudio            │
└──────────────┬──────────────────────────┘
               ↓
┌─────────────────────────────────────────┐
│  Avatar Service (HeyGen/D-ID)           │
│  - Gera avatar falando                  │
│  - Sincroniza com áudio                 │
└──────────────┬──────────────────────────┘
               ↓
┌─────────────────────────────────────────┐
│  Video Service (MoviePy/FFmpeg)         │
│  - Compõe vídeo final                   │
│  - Adiciona intro/outro                 │
│  - Sobrepõe gráficos                    │
└──────────────┬──────────────────────────┘
               ↓
┌─────────────────────────────────────────┐
│  Output: Vídeo final pronto             │
└─────────────────────────────────────────┘
```

## 🚀 Início Rápido

### Pré-requisitos

- Python 3.9+
- FFmpeg instalado no sistema
- Chaves de API (pelo menos uma de cada categoria):
  - LLM: Anthropic Claude ou OpenAI
  - Avatar: D-ID, HeyGen, ou Synthesia
  - TTS: ElevenLabs (recomendado) ou Google TTS

### Instalação

1. Clone o repositório:
```bash
git clone https://github.com/yourusername/ai-social-influencer.git
cd ai-social-influencer
```

2. Instale as dependências:
```bash
pip install -r requirements.txt
```

3. Configure as variáveis de ambiente:
```bash
cp .env.example .env
```

Edite `.env` e adicione suas chaves de API:
```env
ANTHROPIC_API_KEY=sk-ant-...
ELEVENLABS_API_KEY=...
ELEVENLABS_VOICE_ID=...
DID_API_KEY=...
```

### Uso Básico

**Método 1: Usar o pipeline automático**

```bash
python src/pipeline.py "Como a IA está mudando o mundo"
```

**Método 2: Usar como biblioteca Python**

```python
from src.pipeline import VideoPipeline

pipeline = VideoPipeline()
video_path = pipeline.generate_video(
    topic="Benefícios da energia solar",
    target_duration=120,
    tone="informative"
)
print(f"Vídeo gerado: {video_path}")
```

**Método 3: Executar exemplo pronto**

```bash
python examples/simple_example.py
```

## 📚 Documentação Detalhada

### Estrutura do Projeto

```
ai-social-influencer/
├── config/                 # Configurações
│   ├── settings.py        # Settings centralizadas
│   └── __init__.py
├── src/
│   ├── agents/            # Agentes inteligentes
│   │   └── research_agent.py
│   ├── models/            # Modelos de dados
│   │   └── content.py
│   ├── services/          # Serviços de geração
│   │   ├── voice_service.py
│   │   ├── avatar_service.py
│   │   ├── graphics_service.py
│   │   └── video_service.py
│   ├── utils/             # Utilitários
│   │   └── youtube_uploader.py
│   └── pipeline.py        # Orquestrador principal
├── examples/              # Exemplos de uso
│   ├── simple_example.py
│   └── custom_script_example.py
├── output/                # Arquivos gerados
│   ├── videos/
│   ├── audio/
│   ├── graphics/
│   └── scripts/
├── tests/                 # Testes
├── requirements.txt       # Dependências
├── .env.example          # Exemplo de configuração
└── README.md
```

### Configuração dos Serviços

#### LLM Provider (Pesquisa e Roteiro)

**Opção 1: Claude (Recomendado)**
```env
ANTHROPIC_API_KEY=sk-ant-...
LLM_PROVIDER=anthropic
```

**Opção 2: OpenAI**
```env
OPENAI_API_KEY=sk-...
LLM_PROVIDER=openai
```

#### TTS Provider (Voz)

**Opção 1: ElevenLabs (Recomendado - melhor qualidade)**
```env
ELEVENLABS_API_KEY=...
ELEVENLABS_VOICE_ID=...
TTS_PROVIDER=elevenlabs
```

**Opção 2: Google TTS (Gratuito, qualidade OK)**
```env
TTS_PROVIDER=google
```

#### Avatar Provider

**Opção 1: D-ID**
```env
DID_API_KEY=...
AVATAR_PROVIDER=did
```

**Opção 2: HeyGen**
```env
HEYGEN_API_KEY=...
AVATAR_PROVIDER=heygen
```

### Exemplos Avançados

#### Criar vídeo com script personalizado

```python
from src.models.content import Script, ScriptSegment, GraphicSpec
from src.pipeline import VideoPipeline

# Criar script customizado
script = Script(
    topic="Python Tips",
    title="10 Dicas de Python",
    description="Aprenda 10 dicas essenciais de Python",
    tags=["python", "programação"],
    segments=[
        ScriptSegment(
            text="Primeira dica: use list comprehensions",
            duration=10.0,
            graphics=[
                GraphicSpec(
                    type="bar",
                    title="Performance",
                    data={"labels": ["Loop", "Comprehension"], "values": [100, 60]},
                    timestamp=5.0,
                    duration=5.0
                )
            ]
        )
    ]
)

# Gerar vídeo com script customizado
# ... (ver examples/custom_script_example.py)
```

#### Upload para YouTube

```python
from src.utils.youtube_uploader import YouTubeUploader
from src.models.content import VideoMetadata

uploader = YouTubeUploader()
uploader.authenticate()  # Abre navegador para autenticar

metadata = VideoMetadata(
    title="Meu Vídeo Gerado por IA",
    description="Descrição do vídeo",
    tags=["ai", "tech"],
    privacy="private"
)

video_id = uploader.upload_video(video_path, metadata)
```

## 🔧 Customização

### Personalizar Avatar

Para usar seu próprio avatar no D-ID:

1. Faça upload de uma foto em https://studio.d-id.com/
2. Obtenha a URL da imagem
3. Configure no código:

```python
avatar_config = {
    "source_url": "https://sua-imagem.jpg"
}

avatar_service.generate_avatar_video(
    audio_path=audio_path,
    output_filename="video.mp4",
    avatar_config=avatar_config
)
```

### Customizar Voz (ElevenLabs)

1. Clone uma voz ou crie uma em https://elevenlabs.io/
2. Copie o Voice ID
3. Configure em `.env`:
```env
ELEVENLABS_VOICE_ID=seu_voice_id_aqui
```

### Customizar Estilo de Gráficos

Modifique `src/services/graphics_service.py` para ajustar cores, fontes, etc:

```python
fig.update_layout(
    title=spec.title,
    title_font_size=24,
    font=dict(size=18, family="Arial", color="blue"),
    # ... mais customizações
)
```

## 🤖 Automação e Agendamento

### Opção 1: Cron (Linux/Mac)

```bash
# Editar crontab
crontab -e

# Executar todo dia às 9h
0 9 * * * cd /path/to/ai-social-influencer && python src/pipeline.py "Tópico do dia"
```

### Opção 2: Task Scheduler (Windows)

Criar tarefa agendada no Windows Task Scheduler apontando para `src/pipeline.py`

### Opção 3: Python Schedule (Cross-platform)

```python
import schedule
import time
from src.pipeline import VideoPipeline

def generate_daily_video():
    topics = [
        "Tendências de IA em 2024",
        "Como usar ChatGPT no trabalho",
        # ... mais tópicos
    ]

    pipeline = VideoPipeline()
    for topic in topics:
        pipeline.generate_video(topic=topic)
        time.sleep(3600)  # Aguardar 1 hora

schedule.every().day.at("09:00").do(generate_daily_video)

while True:
    schedule.run_pending()
    time.sleep(60)
```

## 💰 Estimativa de Custos

Custo estimado por vídeo (120 segundos):

| Serviço | Provider | Custo/vídeo |
|---------|----------|-------------|
| LLM | Claude/GPT | $0.01 - $0.10 |
| TTS | ElevenLabs | $0.30 - $1.00 |
| Avatar | D-ID | $3.00 - $5.00 |
| Avatar | HeyGen | $5.00 - $8.00 |
| **Total** | | **$3.31 - $14.10** |

Alternativas mais baratas:
- TTS: Google TTS (gratuito)
- Avatar: Usar apenas slides/visualizações (gratuito)

## 🚀 Migração para Cloud

### Deploy no Railway

```bash
# Instalar Railway CLI
npm i -g @railway/cli

# Login e deploy
railway login
railway init
railway up
```

### Deploy na AWS (Lambda)

Ver documentação completa em `/docs/aws-deployment.md` (a ser criado)

## 🧪 Testes

```bash
# Executar todos os testes
pytest

# Executar com coverage
pytest --cov=src tests/
```

## 🤝 Contribuindo

Contribuições são bem-vindas! Por favor:

1. Fork o projeto
2. Crie uma branch para sua feature (`git checkout -b feature/MinhaFeature`)
3. Commit suas mudanças (`git commit -m 'Adiciona MinhaFeature'`)
4. Push para a branch (`git push origin feature/MinhaFeature`)
5. Abra um Pull Request

## 📝 Roadmap

- [ ] Suporte a mais idiomas
- [ ] Integração com Instagram/TikTok
- [ ] Geração de thumbnails automática
- [ ] Legendas automáticas
- [ ] Dashboard web para gerenciamento
- [ ] Análise de performance de vídeos
- [ ] Templates de vídeo customizáveis
- [ ] Suporte a avatares 3D

## ⚠️ Limitações Conhecidas

- Avatares podem parecer artificiais em movimentos rápidos
- TTS gratuito (Google) tem qualidade inferior ao ElevenLabs
- Geração de vídeo pode demorar 5-15 minutos dependendo da duração
- Requer APIs pagas para melhor qualidade

## 📄 Licença

MIT License - veja o arquivo LICENSE para detalhes

## 🆘 Suporte

- **Issues**: Abra uma issue no GitHub
- **Discussões**: Use GitHub Discussions
- **Email**: seu-email@example.com

## 🙏 Agradecimentos

- Anthropic (Claude API)
- OpenAI (GPT API)
- ElevenLabs (TTS)
- D-ID (Avatar)
- Comunidade open source

---

**Feito com ❤️ e IA**
