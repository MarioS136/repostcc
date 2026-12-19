<template>

  <div class="navbar">

    <button
      @click="logout"
    >
      Sair
    </button>

  </div>

</template>

<script setup>

import { useRouter } from 'vue-router'

const router = useRouter()

function logout() {

  localStorage.removeItem('access')
  localStorage.removeItem('refresh')
  localStorage.removeItem('role')

  router.push('/')

}

</script>

<style scoped>

.navbar {

  display: flex;

  justify-content: flex-end;

  margin-bottom: 20px;

}

</style>

