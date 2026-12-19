<template>

<div class="mb-3">
  <input
    v-model="search"
    class="form-control"
    placeholder="Pesquisar por autor, curso ou ano..."
  />
</div>

  <TFCList
    titulo="Todos os TFCs"
    :tfcs="tfcsFiltrados"
  />

</template>

<script setup>

import { ref, computed, onMounted } from 'vue'
import api from '../services/api'
import TFCList from '../components/TFCList.vue'

const search = ref('')
const tfcs = ref([])

const tfcsFiltrados = computed(() => {

  return tfcs.value.filter(tfc => {

    const termo = search.value.toLowerCase()

    return (
      tfc.autor_nome.toLowerCase().includes(termo) ||
      tfc.curso.toLowerCase().includes(termo) ||
      String(tfc.ano).includes(termo)
    )

  })

})

async function carregarTFCS() {

  try {

    const response = await api.get('tfcs/')
    tfcs.value = response.data

  } catch (error) {
    console.error(error)
  }

}

onMounted(() => {
  carregarTFCS()
})

</script>

