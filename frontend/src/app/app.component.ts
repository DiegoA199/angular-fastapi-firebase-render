import { Component } from '@angular/core';
import { RouterOutlet } from '@angular/router';

@Component({
  selector: 'app-root',
  standalone: true,
  imports: [RouterOutlet],
  template: `
    <main class="container">
      <h1>Angular + FastAPI + Firebase</h1>
      <p>Proyecto base desplegable en Render con Angular, FastAPI y Firestore.</p>
      <router-outlet />
    </main>
  `
})
export class AppComponent {}
