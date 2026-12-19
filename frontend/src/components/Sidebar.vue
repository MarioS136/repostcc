<template>

  <button
    class="btn btn-dark menu-btn d-md-none"
    @click="toggleMenu"
  >
    ☰
  </button>

  <div 
    class="sidebar"
    :class="{aberto: menuAberto}"
  >

    <h2>TFC EKUIKUI II</h2>

    <template v-if="role === 'estudante'">

      <router-link to="todos-tfcs" @click="menuAberto = false">
        📚 Todos os TFCs
      </router-link>

      <br><br>

      <router-link to="meus-tfcs" @click="menuAberto = false">
        📄 Meus TFCs
      </router-link>

      <br><br>

      <router-link to="publicar-tfc" @click="menuAberto = false">
        ⬆️ Publicar TFC
      </router-link>

    </template>

    <template v-if="role === 'admin'">

      <router-link to="todos-tfcs">
        📚 Todos os TFCs
      </router-link>

    </template>

    

  </div>

</template>

<script setup>
import { ref } from 'vue'

const role = localStorage.getItem('role')

const menuAberto = ref(false)

function toggleMenu() {
  menuAberto.value = !menuAberto.value
}
</script>

<style scoped>

.sidebar {

  width: 250px;
  min-height: 100vh;

  background: linear-gradient(
    135deg,
    #1f2a44,
    #3b82f6
  );

  color: white;

  padding: 20px;

}

.menu-btn {

  position: fixed;

  top: 10px;

  left: 10px;

  z-index: 1100;

}

.sidebar a {

  display: block;
  padding: 12px;
  margin-bottom: 10px;

  color: white;

  text-decoration: none;

  border-radius: 8px;

  transition: 0.3s;

}

.sidebar a.router-link-active {

  background: #0d6efd;

  color: white;

  font-weight: bold;

}

.sidebar a:hover {
  background: rgba(255,255,255,0.15);
}

/* MOBILE */
@media (max-width: 768px) {

  .sidebar {

    position: fixed;
    top: 0;
    left: -260px;
    height: 100%;
    z-index: 1000;
    transition: 0.3s ease;

  }

  .sidebar.aberto {
    left: 0;
  }
}


</style>
