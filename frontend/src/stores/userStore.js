import { defineStore } from "pinia";
import {ref} from "vue";
import userService from "../services/userService";

export const useUserStore = defineStore("user", () => {

  //states
  const users = ref([])
  const selectedUser = ref(null)
  const loading = ref(false)
  const error = ref(null)

  //fetch all users
  const fetchUsers = async (params = {}) =>{
    loading.value = true

    try{
        const response = await userService.getUsers(params)
        users.value = Array.isArray(response.data) ? response.data : response.data.results ?? [];
        return response.data;
    } catch (err){
        error.value = err.response?.data?.detail || err.message
        throw err
    } finally{
        loading.value = false
    }
  }

  // fetch single user
  const fetchuser = async(userId) => {
    loading.value = true
    error.value = null

    try{
      const response = await userService.getUser(userId)
      selectedUser.value = response.data
      return response.data
    } catch (err){
      error.value = err.response?.data?.detail || err.message
      throw err
    } finally{
      loading.value = false
    }
  }

  return{
    users,
    selectedUser,
    fetchUsers,
    fetchuser,
  }
})
