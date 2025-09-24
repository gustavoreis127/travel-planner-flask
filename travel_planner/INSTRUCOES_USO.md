# 🔑 INSTRUÇÕES IMPORTANTES - CONFIGURAÇÃO DA CHAVE GEMINI

## ⚠️ ATENÇÃO: CONFIGURAÇÃO OBRIGATÓRIA

Para que a aplicação funcione corretamente, você **DEVE** configurar sua chave da API do Google Gemini.

## 📋 Passo a Passo para Configurar a Chave

### 1. Obter a Chave da API do Google Gemini

1. **Acesse o Google AI Studio**: https://makersuite.google.com/app/apikey
2. **Faça login** com sua conta Google
3. **Clique em "Create API Key"** ou "Criar Chave de API"
4. **Copie a chave gerada** (ela será algo como: `AIzaSyD...`)

### 2. Configurar a Chave na Aplicação

**LOCALIZAÇÃO DO ARQUIVO**: `/travel_planner/.env`

1. **Abra o arquivo `.env`** na raiz do projeto `travel_planner`
2. **Localize a linha**:
   ```
   GEMINI_API_KEY=sua_chave_gemini_aqui
   ```
3. **Substitua `sua_chave_gemini_aqui`** pela sua chave real:
   ```
   GEMINI_API_KEY=AIzaSyD1234567890abcdefghijklmnopqrstuvwxyz
   ```
4. **Salve o arquivo**

### 3. Exemplo de Configuração Correta

Seu arquivo `.env` deve ficar assim:

```env
# Configurações da aplicação Travel Planner
# IMPORTANTE: Substitua pela sua chave real do Google Gemini

# Chave da API do Google Gemini
# Obtenha sua chave em: https://makersuite.google.com/app/apikey
GEMINI_API_KEY=AIzaSyD1234567890abcdefghijklmnopqrstuvwxyz

# Configurações do Flask
FLASK_ENV=development
SECRET_KEY=travel_planner_secret_key_2024
```

## 🚨 Problemas Comuns e Soluções

### Erro: "GEMINI_API_KEY não encontrada"
- **Causa**: A chave não foi configurada ou o arquivo `.env` não existe
- **Solução**: Siga os passos acima para configurar a chave

### Erro: "Erro ao gerar roteiro"
- **Causa**: Chave inválida ou sem créditos
- **Solução**: 
  1. Verifique se a chave está correta
  2. Confirme se sua conta Google tem créditos disponíveis
  3. Teste a chave em: https://makersuite.google.com/

### A aplicação não gera roteiros
- **Causa**: Problemas de conectividade ou configuração
- **Solução**:
  1. Verifique sua conexão com a internet
  2. Reinicie a aplicação após configurar a chave
  3. Verifique os logs da aplicação

## 🔄 Reiniciar a Aplicação

Após configurar a chave, **SEMPRE reinicie a aplicação**:

1. **Pare a aplicação** (Ctrl+C no terminal)
2. **Inicie novamente**:
   ```bash
   python run_app.py
   ```

## 💡 Dicas Importantes

### Segurança
- **NUNCA compartilhe** sua chave da API
- **NÃO versione** o arquivo `.env` em repositórios públicos
- **Use apenas** em ambientes seguros

### Custos
- O Google Gemini tem **cota gratuita limitada**
- Monitore seu uso em: https://console.cloud.google.com/
- Para uso intensivo, considere configurar billing

### Backup
- **Anote sua chave** em local seguro
- **Mantenha uma cópia** da configuração funcionando

## 📞 Suporte

Se ainda tiver problemas:

1. **Verifique** se seguiu todos os passos
2. **Confirme** se a chave está correta (sem espaços extras)
3. **Teste** a chave diretamente no Google AI Studio
4. **Reinicie** a aplicação após qualquer alteração

---

## ✅ Checklist de Configuração

- [ ] Obtive minha chave no Google AI Studio
- [ ] Editei o arquivo `.env` na pasta `travel_planner`
- [ ] Substitui `sua_chave_gemini_aqui` pela minha chave real
- [ ] Salvei o arquivo `.env`
- [ ] Reiniciei a aplicação
- [ ] Testei criando um roteiro

**Quando todos os itens estiverem marcados, sua aplicação estará pronta para uso!** 🎉

