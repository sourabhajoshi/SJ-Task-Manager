<template>
  <q-page class="q-pa-lg bg-grey-1">
    <!-- Page Header -->
    <div class="row items-center justify-between q-mb-lg q-col-gutter-md">
      <div>
        <div class="text-h5 text-weight-bold">User Management</div>
        <div class="text-grey-6 q-mt-xs">
          Manage users, roles and account access
        </div>
      </div>

      <q-btn
        color="primary"
        icon="person_add"
        label="Add User"
        unelevated
        no-caps
        @click="openCreateDialog"
      />
    </div>

    <!-- Main Content -->
    <q-card flat bordered class="rounded-borders">
      <!-- Search and Filters -->
      <q-card-section class="row q-col-gutter-md items-center">
        <div class="col-12 col-md-6">
          <q-input
            v-model="search"
            outlined
            dense
            clearable
            placeholder="Search users by name or email..."
          >
            <template #prepend>
              <q-icon name="search" />
            </template>
          </q-input>
        </div>

        <div class="col-6 col-md-3">
          <q-select
            v-model="roleFilter"
            :options="roleOptions"
            outlined
            dense
            label="Role"
          />
        </div>

        <div class="col-6 col-md-3">
          <q-select
            v-model="statusFilter"
            :options="statusOptions"
            outlined
            dense
            label="Status"
          />
        </div>
      </q-card-section>

      <!-- Users Table -->
      <q-table
        :rows="filteredUsers"
        :columns="columns"
        row-key="id"
        flat
        :loading="loading"
        :pagination="{ rowsPerPage: 10 }"
      >
        <template #body-cell-name="props">
          <q-td :props="props">
            <div class="row items-center no-wrap">
              <q-avatar color="blue-1" text-color="primary" size="36px">
                {{ props.row.name.charAt(0).toUpperCase() }}
              </q-avatar>

              <div class="q-ml-sm text-weight-medium">
                {{ props.row.name }}
              </div>
            </div>
          </q-td>
        </template>

        <template #body-cell-role="props">
          <q-td :props="props">
            <q-badge
              :color="props.row.role === 'Admin' ? 'purple-1' : 'blue-1'"
              :text-color="props.row.role === 'Admin' ? 'purple' : 'primary'"
              :label="props.row.role"
              class="q-pa-sm"
            />
          </q-td>
        </template>

        <template #body-cell-status="props">
          <q-td :props="props">
            <q-badge
              :color="props.row.status === 'Active' ? 'positive' : 'grey'"
              rounded
              class="q-mr-xs"
            />
            {{ props.row.status }}
          </q-td>
        </template>

        <template #body-cell-actions="props">
          <q-td :props="props">
            <q-btn
              flat round dense
              icon="visibility"
              color="grey-7"
              @click="viewUser(props.row)"
            >
              <q-tooltip>View</q-tooltip>
            </q-btn>

            <q-btn
              flat round dense
              icon="edit"
              color="primary"
              @click="editUser(props.row)"
            >
              <q-tooltip>Edit</q-tooltip>
            </q-btn>

            <q-btn
              flat round dense
              icon="delete_outline"
              color="negative"
              @click="confirmDelete(props.row)"
            >
              <q-tooltip>Delete</q-tooltip>
            </q-btn>
          </q-td>
        </template>
      </q-table>
    </q-card>

    <!-- Add / Edit User Dialog -->
    <q-dialog v-model="userDialog">
      <q-card style="width: 450px; max-width: 95vw">
        <q-card-section>
          <div class="text-h6">
            {{ editingUserId ? 'Edit User' : 'Add New User' }}
          </div>
        </q-card-section>

        <q-form @submit="saveUser">
          <q-card-section class="q-gutter-md">
            <q-input
              v-model="form.name"
              outlined
              label="Full Name"
              :rules="[val => !!val?.trim() || 'Name is required']"
            />

            <q-input
              v-model="form.email"
              outlined
              type="email"
              label="Email Address"
              :rules="[
                val => /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(val) || 'Enter a valid email'
              ]"
            />

            <q-select
              v-model="form.role"
              outlined
              :options="['Admin', 'User']"
              label="Role"
            />

            <q-select
              v-model="form.status"
              outlined
              :options="['Active', 'Inactive']"
              label="Status"
            />
          </q-card-section>

          <q-card-actions align="right">
            <q-btn flat label="Cancel" v-close-popup />
            <q-btn
              unelevated
              color="primary"
              type="submit"
              :label="editingUserId ? 'Save Changes' : 'Create User'"
            />
          </q-card-actions>
        </q-form>
      </q-card>
    </q-dialog>

    <!-- View User Dialog -->
    <q-dialog v-model="viewDialog">
      <q-card style="width: 400px; max-width: 95vw">
        <q-card-section>
          <div class="text-h6">User Details</div>
        </q-card-section>

        <q-card-section v-if="selectedUser" class="q-gutter-sm">
          <div><strong>Name:</strong> {{ selectedUser.name }}</div>
          <div><strong>Email:</strong> {{ selectedUser.email }}</div>
          <div><strong>Role:</strong> {{ selectedUser.role }}</div>
          <div><strong>Status:</strong> {{ selectedUser.status }}</div>
          <div><strong>Joined:</strong> {{ selectedUser.joined }}</div>
        </q-card-section>

        <q-card-actions align="right">
          <q-btn flat label="Close" v-close-popup />
        </q-card-actions>
      </q-card>
    </q-dialog>
  </q-page>
</template>

<script setup>
import { ref, computed } from 'vue'
import { useQuasar } from 'quasar'

const $q = useQuasar()

const search = ref('')
const roleFilter = ref('All Roles')
const statusFilter = ref('All Statuses')
const loading = ref(false)

const roleOptions = ['All Roles', 'Admin', 'User']
const statusOptions = ['All Statuses', 'Active', 'Inactive']

const columns = [
  { name: 'name', label: 'Name', field: 'name', align: 'left', sortable: true },
  { name: 'email', label: 'Email', field: 'email', align: 'left', sortable: true },
  { name: 'role', label: 'Role', field: 'role', align: 'left', sortable: true },
  { name: 'status', label: 'Status', field: 'status', align: 'left', sortable: true },
  { name: 'joined', label: 'Joined Date', field: 'joined', align: 'left', sortable: true },
  { name: 'actions', label: 'Actions', field: 'actions', align: 'center' }
]

// Local demonstration data. Replace with Django API results.
const users = ref([
  { id: 1, name: 'Rahul Sharma', email: 'rahul@example.com', role: 'Admin', status: 'Active', joined: '2026-12-01' },
  { id: 2, name: 'Priya Patel', email: 'priya@example.com', role: 'User', status: 'Active', joined: '2026-12-05' },
  { id: 3, name: 'Amit Kumar', email: 'amit@example.com', role: 'User', status: 'Inactive', joined: '2026-12-08' }
])

const filteredUsers = computed(() => {
  const query = (search.value || '').toLowerCase()

  return users.value.filter(user => {
    const matchesSearch =
      user.name.toLowerCase().includes(query) ||
      user.email.toLowerCase().includes(query)

    const matchesRole =
      roleFilter.value === 'All Roles' || user.role === roleFilter.value

    const matchesStatus =
      statusFilter.value === 'All Statuses' || user.status === statusFilter.value

    return matchesSearch && matchesRole && matchesStatus
  })
})

const userDialog = ref(false)
const viewDialog = ref(false)
const editingUserId = ref(null)
const selectedUser = ref(null)

const emptyForm = () => ({
  name: '',
  email: '',
  role: 'User',
  status: 'Active'
})

const form = ref(emptyForm())

function openCreateDialog() {
  editingUserId.value = null
  form.value = emptyForm()
  userDialog.value = true
}

function editUser(user) {
  editingUserId.value = user.id
  form.value = {
    name: user.name,
    email: user.email,
    role: user.role,
    status: user.status
  }
  userDialog.value = true
}

function viewUser(user) {
  selectedUser.value = user
  viewDialog.value = true
}

function saveUser() {
  if (editingUserId.value !== null) {
    const index = users.value.findIndex(u => u.id === editingUserId.value)

    if (index !== -1) {
      users.value[index] = {
        ...users.value[index],
        ...form.value
      }
    }
  } else {
    users.value.push({
      id: Math.max(0, ...users.value.map(u => u.id)) + 1,
      ...form.value,
      joined: new Date().toISOString().slice(0, 10)
    })
  }

  userDialog.value = false
}

function confirmDelete(user) {
  $q.dialog({
    title: 'Delete User',
    message: `Are you sure you want to delete ${user.name}?`,
    cancel: true,
    persistent: true
  }).onOk(() => {
    users.value = users.value.filter(u => u.id !== user.id)
  })
}
</script>
