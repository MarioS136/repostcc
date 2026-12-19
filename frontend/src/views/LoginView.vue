<template>

<div class="login-page">

  <div class="container">

    <div class="row justify-content-center">

      <div class="col-md-5">

        <div class="card shadow-lg border-0 login-card">

          <div class="card-body p-4">

            <h2 class="text-center mb-3">
              Repositório de TFCs
            </h2>

            <p class="text-center text-muted">
              Sistema de Gestão de Trabalhos de Fim de Curso
            </p>

            <form @submit.prevent="login">

              <div class="mb-3">

                <input
                  v-model="identificador"
                  class="form-control"
                  placeholder="Número de estudante ou admin"
                >

              </div>

              <div class="mb-3">

                <input
                  v-model="senha"
                  type="password"
                  class="form-control"
                  placeholder="Senha"
                >

              </div>

              <button
                class="btn btn-primary w-100"
              >
                Entrar
              </button>

            </form>

          </div>

        </div>

      </div>

    </div>

  </div>

</div>

</template>


<script setup>
import { ref } from 'vue'
import { useRouter } from 'vue-router'
import api from '../services/api'

const router = useRouter()

const identificador = ref('')
const senha = ref('')

async function login() {

  try {

    let dados = {
      senha: senha.value
    }

    if (identificador.value.toLowerCase() === 'admin') {

      dados.username = identificador.value

    } else {

      dados.numero_estudante = identificador.value

    }

    const response = await api.post(
      'login/',
      dados
    )

    localStorage.setItem(
      'access',
      response.data.access
    )

    localStorage.setItem(
      'refresh',
      response.data.refresh
    )

    localStorage.setItem(
      'role',
      response.data.role
    )

    if (response.data.role === 'admin') {

    router.push('/dashboard/todos-tfcs')

} else {

    router.push('/dashboard/meus-tfcs')

}

  } catch (error) {

    alert('Login inválido')
  }
}
</script>

<style scoped>

.login-page {

  min-height: 100vh;

  display: flex;

  align-items: center;

  justify-content: center;

  background: linear-gradient(
    135deg,
    #1f2a44,
    #3b82f6
  );

}

.login-card {

  border-radius: 20px;

  backdrop-filter: blur(10px);

}

.card-body {

  padding: 35px;

}

h2 {

  font-weight: bold;

  color: #1f2a44;

}

.form-control {

  height: 50px;

}

.btn-primary {

  height: 50px;

  font-weight: bold;

}

</style>

