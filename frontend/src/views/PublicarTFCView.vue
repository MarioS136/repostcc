<template>

  <div class="form-container">

    <h2>Publicar TFC</h2>

    <form @submit.prevent="enviar">

      <input v-model="form.titulo" placeholder="Título" required />

      <input v-model="form.curso" placeholder="Curso" required />

      <input v-model="form.ano" type="number" placeholder="Ano" required />

      <textarea v-model="form.resumo" placeholder="Resumo"></textarea>

      <input v-model="form.palavras_chave" placeholder="Palavras-chave" />

      <input type="file" @change="handleFile" accept=".pdf,.doc,.docx" />

      <button type="submit">Publicar</button>

    </form>

  </div>

</template>

<script setup>

import { reactive } from 'vue'
import api from '../services/api'

const form = reactive({
  titulo: '',
  curso: '',
  ano: '',
  resumo: '',
  palavras_chave: '',
  arquivo: null
})

function handleFile(e) {
  form.arquivo = e.target.files[0]
}

async function enviar() {

  const data = new FormData()

  data.append('titulo', form.titulo)
  data.append('curso', form.curso)
  data.append('ano', form.ano)
  data.append('resumo', form.resumo)
  data.append('palavras_chave', form.palavras_chave)

  if (form.arquivo) {
    data.append('arquivo', form.arquivo)
  }

  try {

    await api.post('tfcs/criar/', data, {
      headers: {
        'Content-Type': 'multipart/form-data'
      }
    })

    alert('TFC publicado com sucesso!')

  } catch (err) {

    console.log(err)
    alert('Erro ao publicar TFC')

  }

}

</script>

<style scoped>

.form-container {
  max-width: 600px;
  background: white;
  padding: 20px;
  border-radius: 10px;
}

input, textarea {
  width: 100%;
  margin-bottom: 10px;
  padding: 10px;
}

button {
  padding: 10px;
  background: #1f2a44;
  color: white;
  border: none;
  cursor: pointer;
}

</style>

