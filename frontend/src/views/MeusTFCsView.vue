<template>

  <TFCList
    titulo="Meus TFCs"
    :tfcs="tfcs"
  />

</template>

<script setup>

import { ref, onMounted } from 'vue'
import api from '../services/api'
import TFCList from '../components/TFCList.vue'

const tfcs = ref([])

async function carregarTFCS() {

  try {

    const response = await api.get(
      'tfcs/meus/'
    )

    tfcs.value = response.data

  } catch (error) {

    console.error(error)

  }

}

onMounted(() => {

  carregarTFCS()

})

</script>

