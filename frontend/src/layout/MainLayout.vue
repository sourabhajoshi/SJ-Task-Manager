<template>
  <q-layout view="hHh lpR fFf" class="bg-grey-1">

    <!-- ================= HEADER ================= -->
    <q-header
      elevated
      class="bg-white text-grey-8 q-py-xs"
      height-hint="58"
    >
      <q-toolbar>

        <!-- Sidebar Toggle -->
        <q-btn
          flat
          dense
          round
          icon="menu"
          aria-label="Menu"
          @click="toggleLeftDrawer"
        />

        <!-- Application Name -->
        <q-btn
          flat
          no-caps
          no-wrap
          class="q-ml-xs"
          to="/users"
        >
          <q-icon
            name="task_alt"
            color="primary"
            size="28px"
          />

          <q-toolbar-title
            shrink
            class="text-weight-bold q-ml-sm"
          >
            Todo Management
          </q-toolbar-title>
        </q-btn>

        <q-space />

        <!-- User Account -->
        <q-btn round flat aria-label="Account">
          <q-avatar size="32px">
            <img
              src="https://cdn.quasar.dev/img/boy-avatar.png"
              alt="User avatar"
            />
          </q-avatar>

          <q-tooltip>Account</q-tooltip>
        </q-btn>

      </q-toolbar>
    </q-header>


    <!-- ================= SIDEBAR ================= -->
    <q-drawer
      v-model="leftDrawerOpen"
      show-if-above
      bordered
      class="bg-grey-2"
      :width="240"
    >
      <q-scroll-area class="fit">

        <q-list padding>

          <!-- Sidebar Heading -->
          <q-item-label
            header
            class="text-grey-7 text-weight-bold"
          >
            MAIN MENU
          </q-item-label>

          <!-- Dynamic Sidebar Links -->
          <q-item
            v-for="link in sidebarLinks"
            :key="link.text"
            v-ripple
            clickable
            :to="link.to"
            active-class="bg-blue-1 text-primary"
          >

            <q-item-section avatar>
              <q-icon :name="link.icon" />
            </q-item-section>

            <q-item-section>
              <q-item-label>
                {{ link.text }}
              </q-item-label>
            </q-item-section>

          </q-item>

        </q-list>

      </q-scroll-area>
    </q-drawer>


    <!-- ================= MAIN CONTENT ================= -->
    <q-page-container>

      <!-- Child pages will render here -->
      <router-view />

    </q-page-container>

  </q-layout>
</template>


<script setup>
import { ref } from 'vue'


// Controls sidebar visibility
const leftDrawerOpen = ref(false)


// Sidebar navigation links
// Add more links here in the future
const sidebarLinks = [
  {
    icon: 'manage_accounts',
    text: 'User Management',
    to: '/users'
  }
]


// Toggle sidebar
function toggleLeftDrawer() {
  leftDrawerOpen.value = !leftDrawerOpen.value
}
</script>


<style scoped lang="scss">
.q-drawer {
  .q-item {
    border-radius: 8px;
    margin: 4px 8px;
    min-height: 44px;
  }

  .q-item:hover {
    background-color: #e3f2fd;
  }
}
</style>
