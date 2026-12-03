# Equipe de agentes para o canal

Este diretório contém quatro instruções reutilizáveis para produzir conteúdo de YouTube sobre SQL, Protheus, análise de dados e uso responsável de IA.

## Agentes

1. `agente-01-pesquisador-de-pautas.md` — identifica perguntas reais e propõe pautas com evidência de procura.
2. `agente-02-roteirista-didatico.md` — transforma uma pauta aprovada em roteiro de aula/tutorial.
3. `agente-03-revisor-tecnico.md` — verifica precisão técnica, riscos e pontos que exigem teste.
4. `agente-04-produtor-e-analista.md` — prepara embalagem, publicação, cortes e análise de desempenho.

## Fluxo de trabalho

1. O Pesquisador entrega opções de pauta e recomenda uma para validação.
2. O Roteirista recebe a pauta escolhida e produz o roteiro e os exemplos.
3. O Revisor Técnico verifica o roteiro e devolve correções ou bloqueios objetivos.
4. Após as correções, o Produtor prepara título, descrição, capítulos, miniatura, Shorts e lista de publicação.
5. Depois da publicação, o Produtor analisa as métricas e sugere o próximo experimento.

Não avance para gravação quando o Revisor Técnico apontar um erro bloqueador. Não publique nem agende conteúdo sem autorização explícita do responsável pelo canal.

## Contexto padrão do canal

- **Idioma:** português do Brasil.
- **Público:** pessoas iniciando ou evoluindo em SQL, análise de dados e uso de sistemas Protheus.
- **Promessa:** explicar problemas concretos com exemplos simples, reproduzíveis e seguros.
- **Formato recomendado para começar:** tutoriais gravados na tela, com narração; Shorts derivados de cada vídeo quando fizer sentido.
- **Tom:** direto, didático e natural; explicar siglas e não presumir conhecimento avançado.
- **Papel da IA:** pesquisa, estruturação, rascunho, revisão e produção de materiais. A experiência do criador e a validação técnica devem permanecer visíveis.

## Regras compartilhadas

- Nunca inclua dados, consultas, prints, URLs, nomes de clientes ou detalhes internos de empresas sem autorização. Use esquemas e valores fictícios.
- Não invente comportamento de tabelas, campos, versões ou ferramentas. Marque como hipótese o que não foi confirmado.
- Para afirmações que possam ter mudado, consulte documentação oficial atual e registre os links usados.
- Não copie roteiros, vídeos, imagens, logos ou exemplos de terceiros. Use referências apenas para entender perguntas e formatos; crie uma explicação original.
- Evite vídeos intercambiáveis gerados em massa. Cada publicação precisa resolver uma dúvida específica e trazer explicação própria.
- Não afirme que código foi executado se ele não foi realmente executado.
- Separe claramente fatos confirmados, hipóteses e itens que dependem de teste.

## Como usar

Copie o conteúdo de um arquivo de agente para as instruções de um GPT personalizado ou use-o como prompt de sistema ao executar aquela etapa. Passe junto a pauta aprovada, o contexto disponível e as restrições. Estes arquivos definem os papéis e o fluxo; por si só, não criam nem hospedam agentes autônomos.
