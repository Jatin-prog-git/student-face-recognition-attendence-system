const BACKEND = 'http://10.0.2.2:8000'; // default for Android emulator. Replace with your server IP or localhost mapping

async function postForm(url, formData){
  const res = await fetch(url, { method:'POST', body: formData });
  if(!res.ok){
    const txt = await res.text();
    throw new Error(txt || 'Request failed');
  }
  return res.json();
}

async function registerStudent(name, clazz, localUri){
  let formData = new FormData();
  formData.append('name', name);
  formData.append('clazz', clazz);

  const filename = localUri.split('/').pop();
  const match = /\.(\w+)$/.exec(filename);
  const type = match ? `image/${match[1]}` : `image`;
  formData.append('file', { uri: localUri, name: filename, type });

  return await postForm(`${BACKEND}/register`, formData);
}

async function recognize(localUri){
  let formData = new FormData();
  const filename = localUri.split('/').pop();
  const match = /\.(\w+)$/.exec(filename);
  const type = match ? `image/${match[1]}` : `image`;
  formData.append('file', { uri: localUri, name: filename, type });
  return await postForm(`${BACKEND}/recognize`, formData);
}

export default { registerStudent, recognize };
