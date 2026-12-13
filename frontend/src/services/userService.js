import { api } from 'boot/axios';

const userService = {

  // get all the users from the backend API
  getUsers(params = {}) {
    return api.get('/users', { params });
  },

  // get a single user by ID from the backend API
  getUser(userId) {
    return api.get(`/users/${userId}`);
  },

  // create a new user in the backend API
  createUser(userData) {
    return api.post('/users', userData);
  },

  // update an existing user in the backend API
  updateUser(userId, userData) {
    return api.put(`/users/${userId}`, userData);
  },

  // updated partial user data in the backend API
  partialUpdateUser(userid, userData){
    return api.patch(`/users/${userid}`, userData);
  },

  // delete a user by ID from the backend API
  deleteUser(userId){
    return api.delete(`/users/${userId}`);
  }
}

export default userService;
