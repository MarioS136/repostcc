<template>
  <div>
    <h2>{{ titulo }}</h2>

    <div class="table-responsive-md">
      <table class="table table-striped table-hover">
        <thead class="thead-dark">
          <tr>
            <th>Título</th>
            <th>Autor</th>
            <th>Curso</th>
            <th>Ano</th>
            <th>Palavras-chave</th>
            <th>Ficheiro</th>
          </tr>
        </thead>

        <tbody>
          <tr v-for="tfc in tfcs" :key="tfc.id">
            <td>{{ tfc.titulo }}</td>
            <td>{{ tfc.autor_nome }}</td>
            <td>{{ tfc.curso }}</td>
            <td>{{ tfc.ano }}</td>
            <td>{{ tfc.palavras_chave }}</td>
            <td>
              <a
              v-if="tfc.arquivo"
              :href="BASE_URL + tfc.arquivo"
              target="_blank"
              class="btn btn-sm btn-success"
            >
              Download
            </a>

            <span v-else class="text-muted">
              Sem ficheiro
            </span>
            </td>
          </tr>
        </tbody>
      </table>
    </div>
  </div>
</template>

<script setup>

defineProps({
  titulo: String,
  tfcs: Array
})

const BASE_URL = 'http://127.0.0.1:8000'

</script>

<style scoped>
h2 {
  margin-bottom: 20px;
}

.badge {
  font-size: 90%;
}

.table td, .table th {
  vertical-align: middle;
}

</style>