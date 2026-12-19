import { createRouter, createWebHistory } from 'vue-router'

import LoginView from '../views/LoginView.vue'
import DashboardView from '../views/DashboardView.vue'
import MeusTFCsView from '../views/MeusTFCsView.vue'
import TodosTFCsView from '../views/TodosTFCsView.vue'
import PublicarTFCView from '../views/PublicarTFCView.vue'

const routes = [
  { path: '/', component: LoginView },

  {
    path: '/dashboard',
    component: DashboardView,
    children: [
      { path: '', redirect: 'todos-tfcs' },

      { path: 'meus-tfcs', component: MeusTFCsView },

      { path: 'todos-tfcs', component: TodosTFCsView },

      { path: 'publicar-tfc', component: PublicarTFCView }
    ]
  }
]

const router = createRouter({
  history: createWebHistory(),
  routes
})

router.beforeEach((to, from, next) => {
  const token = localStorage.getItem('access')

  if (to.path !== '/' && !token) {
    next('/')
  } else {
    next()
  }
})

export default router

