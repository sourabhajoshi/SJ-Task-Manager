const routes = [
  {
    path: '/',
    component: () => import('../layout/MainLayout.vue'),
    children: [
      {
        path: '',
        redirect: '/users',
      },
      {
        path: 'users',
        name: "user-management",
        component: () => import('../pages/UserPage.vue'),
      },
    ]
  },
]

export default routes
